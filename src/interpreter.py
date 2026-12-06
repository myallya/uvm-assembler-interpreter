"""Интерпретатор УВМ и работа с памятью."""
import math
import xml.etree.ElementTree as ET
from src.isa import OPCODE_LOAD, OPCODE_READ, OPCODE_WRITE, OPCODE_SQRT

class Memory:
    """Модель объединенной памяти команд и данных."""
    def __init__(self, size=4096):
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
        self.registers = [0] * 16

    def fetch_and_decode(self, binary_data: bytes) -> tuple:
        """Чтение 6 байт и декодирование."""
        chunk = binary_data[self.pc:self.pc + 6]
        if len(chunk) < 6:
            return None
        val = int.from_bytes(chunk, byteorder='little')
        opcode = val & 0xFF
        
        if opcode == OPCODE_LOAD:
            return (opcode, (val >> 8) & 0xF, (val >> 12) & 0xFF)
        if opcode == OPCODE_READ:
            return (opcode, (val >> 8) & 0xF, (val >> 12) & 0xF, (val >> 16) & 0xFFFF)
        if opcode == OPCODE_WRITE:
            return (opcode, (val >> 8) & 0xF, (val >> 12) & 0xFFFFFFFF)
        if opcode == OPCODE_SQRT:
            return (opcode, (val >> 8) & 0xF, (val >> 12) & 0xF)
        return None

    def run(self, binary_data: bytes):
        """Выполнение программы."""
        self.pc = 0
        while self.pc < len(binary_data):
            instr = self.fetch_and_decode(binary_data)
            if not instr:
                break
            self.execute(instr)
            self.pc += 6

    def execute(self, instr: tuple):
        """Выполнение одной команды."""
        op = instr[0]
        if op == OPCODE_LOAD:
            b, c = instr[1], instr[2]
            self.registers[b] = c
        elif op == OPCODE_READ:
            b, c, d = instr[1], instr[2], instr[3]
            self.registers[b] = self.memory.data[self.registers[c] + d]
        elif op == OPCODE_WRITE:
            b, c = instr[1], instr[2]
            self.memory.data[c] = self.registers[b]
        elif op == OPCODE_SQRT:
            b, c = instr[1], instr[2]
            # Берем адрес из регистра c
            address = self.registers[c]
            # Читаем значение из памяти по этому адресу
            val = self.memory.data[address]
            # Считаем корень
            self.registers[b] = int(math.isqrt(val)) if val >= 0 else 0