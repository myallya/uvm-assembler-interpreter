"""Ассемблер для УВМ. Разбор текстового представления команд."""
from src.isa import (
    OPCODE_LOAD, 
    OPCODE_READ, 
    OPCODE_WRITE, 
    OPCODE_SQRT, 
    Instruction,
    MASK_8_BIT, 
    MASK_4_BIT, 
    MASK_16_BIT, 
    MASK_32_BIT
)

def parse_line(line: str) -> Instruction:
    """
    Разбирает одну строку ассемблера в объект Instruction.
    Возвращает None, если строка пустая или является комментарием.
    Выбрасывает ValueError, если команда неизвестна.
    """
    # Очищаем строку от пробелов по краям
    clean_line = line.strip()
    # Пропускаем пустые строки и комментарии (если используем #)
    if not clean_line or clean_line.startswith("#"):
        return None
    # Разбиваем строку по пробелам или запятым
    parts = clean_line.replace(",", " ").split()
    mnemonic = parts[0].lower()
    try:
        # Преобразуем аргументы в целые числа
        args = [int(x) for x in parts[1:]]
    except ValueError:
        raise ValueError(f"Аргументы должны быть числами: {line}")
    # Сопоставляем мнемонику с опкодом
    if mnemonic == "load":
        return Instruction(OPCODE_LOAD, tuple(args))
    elif mnemonic == "read":
        return Instruction(OPCODE_READ, tuple(args))
    elif mnemonic == "write":
        return Instruction(OPCODE_WRITE, tuple(args))
    elif mnemonic == "sqrt":
        return Instruction(OPCODE_SQRT, tuple(args))
    else:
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
        return val.to_bytes(6, byteorder='little')
        
    if op == OPCODE_READ:
        b, c, d = instr.operands
        # Здесь C занимает 4 бита (12-15), а D — 16 бит (16-31)
        val = (op & MASK_8_BIT) | ((b & MASK_4_BIT) << 8) | ((c & MASK_4_BIT) << 12) | ((d & MASK_16_BIT) << 16)
        return val.to_bytes(6, byteorder='little')
        
    if op == OPCODE_WRITE:
        b, c = instr.operands
        # Внимание! В write поле B занимает 4 бита (8-11), а C — 28 бит (12-40)!
        val = (op & MASK_8_BIT) | ((b & MASK_4_BIT) << 8) | ((c & MASK_32_BIT) << 12)
        return val.to_bytes(6, byteorder='little')
        
    if op == OPCODE_SQRT:
        b, c = instr.operands
        val = (op & MASK_8_BIT) | ((b & MASK_4_BIT) << 8) | ((c & MASK_4_BIT) << 12)
        return val.to_bytes(6, byteorder='little')
        
    raise ValueError("Неизвестный опкод")