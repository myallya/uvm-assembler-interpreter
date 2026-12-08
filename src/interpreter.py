"""Интерпретатор УВМ и работа с памятью."""

import math
import xml.etree.ElementTree as ET
from src.isa import (
    OPCODE_LOAD, OPCODE_READ, OPCODE_WRITE, OPCODE_SQRT,
    COMMAND_SIZE, REGISTERS_COUNT, MEMORY_SIZE,
    MASK_8_BIT, MASK_4_BIT, MASK_16_BIT, MASK_32_BIT
)

class Memory:
    """Модель объединенной памяти команд и данных."""
    
    def __init__(self, size=MEMORY_SIZE):
        self.data = [0] * size
        self.size = size

    def dump_to_xml(self, start: int, end: int, filename: str):
        """Сохранение дампа памяти в формате XML."""
        root = ET.Element("memory_dump")
        for addr in range(start, end):
            if addr < self.size:
                cell = ET.SubElement(root, "cell", address=str(addr))
                cell.text = str(self.data[addr])
        ET.indent(root, space="  ")
        tree = ET.ElementTree(root)
        tree.write(filename, encoding="utf-8", xml_declaration=True)

class Interpreter:
    """Основной цикл интерпретации."""
    
    def __init__(self, memory: Memory):
        self.memory = memory
        self.pc = 0
        self.registers = [0] * REGISTERS_COUNT

    def fetch_and_decode(self, binary_data: bytes) -> tuple:
        """Чтение 6 байт и декодирование."""
        chunk = binary_data[self.pc:self.pc + COMMAND_SIZE]
        if len(chunk) < COMMAND_SIZE:
            return None
        val = int.from_bytes(chunk, byteorder='little')
        opcode = val & MASK_8_BIT
        
        if opcode == OPCODE_LOAD:
            return (opcode, (val >> 8) & MASK_4_BIT, (val >> 12) & MASK_8_BIT)
        if opcode == OPCODE_READ:
            return (opcode, (val >> 8) & MASK_4_BIT, (val >> 12) & MASK_4_BIT, (val >> 16) & MASK_16_BIT)
        if opcode == OPCODE_WRITE:
            return (opcode, (val >> 8) & MASK_4_BIT, (val >> 12) & MASK_32_BIT)
        if opcode == OPCODE_SQRT:
            return (opcode, (val >> 8) & MASK_4_BIT, (val >> 12) & MASK_4_BIT)
        return None

    def run(self, binary_data: bytes):
        """Выполнение программы."""
        self.pc = 0
        while self.pc < len(binary_data):
            instr = self.fetch_and_decode(binary_data)
            if not instr:
                break
            self.execute(instr)
            self.pc += COMMAND_SIZE

    def execute(self, instr: tuple):
        """Выполнение одной команды."""
        op = instr[0]
        if op == OPCODE_LOAD:
            b, c = instr[1], instr[2]
            self.registers[b] = c
        elif op == OPCODE_READ:
            b, c, d = instr[1], instr[2], instr[3]
            addr = self.registers[c] + d
            self.registers[b] = self.memory.data[addr]
        elif op == OPCODE_WRITE:
            b, c = instr[1], instr[2]
            self.memory.data[c] = self.registers[b]
        elif op == OPCODE_SQRT:
            b, c = instr[1], instr[2]
            address = self.registers[c]
            val = self.memory.data[address]
            self.registers[b] = int(math.isqrt(val)) if val >= 0 else 0