"""Определение архитектуры учебной виртуальной машины (УВМ)."""

from dataclasses import dataclass

# Константы опкодов
OPCODE_LOAD = 95
OPCODE_READ = 39
OPCODE_WRITE = 216
OPCODE_SQRT = 173

# Константы размеров и масок
COMMAND_SIZE = 6
REGISTERS_COUNT = 16
MEMORY_SIZE = 4096
MASK_8_BIT = 0xFF
MASK_4_BIT = 0xF
MASK_16_BIT = 0xFFFF
MASK_32_BIT = 0xFFFFFFFF

@dataclass(frozen=True)
class Instruction:
    """Промежуточное представление команды."""
    opcode: int
    operands: tuple[int, ...]