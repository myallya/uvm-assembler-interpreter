"""Ассемблер для УВМ. Разбор текстового представления команд."""
from src.isa import (
    OPCODE_LOAD, 
    OPCODE_READ, 
    OPCODE_WRITE, 
    OPCODE_SQRT, 
    Instruction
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