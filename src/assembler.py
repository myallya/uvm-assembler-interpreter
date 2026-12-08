"""Ассемблер для УВМ. Разбор текстового представления команд."""

from src.isa import (
    OPCODE_LOAD, OPCODE_READ, OPCODE_WRITE, OPCODE_SQRT,
    Instruction, MASK_8_BIT, MASK_4_BIT, MASK_16_BIT, MASK_32_BIT,
    COMMAND_SIZE
)

def parse_line(line: str) -> Instruction:
    """Разбирает одну строку ассемблера в объект Instruction."""
    line_without_comment = line.split('#')[0]
    clean_line = line_without_comment.strip()
    
    if not clean_line:
        return None
    
    parts = clean_line.replace(",", " ").split()
    mnemonic = parts[0].lower()
    
    try:
        args = [int(x) for x in parts[1:]]
    except ValueError as exc:
        raise ValueError(f"Аргументы должны быть числами: {line}") from exc

    if mnemonic == "load":
        return Instruction(OPCODE_LOAD, tuple(args))
    if mnemonic == "read":
        return Instruction(OPCODE_READ, tuple(args))
    if mnemonic == "write":
        return Instruction(OPCODE_WRITE, tuple(args))
    if mnemonic == "sqrt":
        return Instruction(OPCODE_SQRT, tuple(args))
    
    raise ValueError(f"Неизвестная команда: {mnemonic}")

def parse_file(filepath: str) -> list:
    """Читает файл и возвращает список объектов Instruction."""
    instructions = []
    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            instr = parse_line(line)
            if instr is not None:
                instructions.append(instr)
    return instructions

def assemble_instruction(instr: Instruction) -> bytes:
    """Преобразование промежуточного представления в бинарный код."""
    op = instr.opcode
    
    if op == OPCODE_LOAD:
        addr, const = instr.operands
        val = (op & MASK_8_BIT) | ((addr & MASK_4_BIT) << 8) | ((const & MASK_8_BIT) << 12)
        return val.to_bytes(COMMAND_SIZE, byteorder='little')
        
    if op == OPCODE_READ:
        b, c, d = instr.operands
        val = (op & MASK_8_BIT) | ((b & MASK_4_BIT) << 8) | ((c & MASK_4_BIT) << 12) | ((d & MASK_16_BIT) << 16)
        return val.to_bytes(COMMAND_SIZE, byteorder='little')
        
    if op == OPCODE_WRITE:
        b, c = instr.operands
        val = (op & MASK_8_BIT) | ((b & MASK_4_BIT) << 8) | ((c & MASK_32_BIT) << 12)
        return val.to_bytes(COMMAND_SIZE, byteorder='little')
        
    if op == OPCODE_SQRT:
        b, c = instr.operands
        val = (op & MASK_8_BIT) | ((b & MASK_4_BIT) << 8) | ((c & MASK_4_BIT) << 12)
        return val.to_bytes(COMMAND_SIZE, byteorder='little')
        
    raise ValueError("Неизвестный опкод")