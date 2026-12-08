"""Юнит-тесты для проверки работы ассемблера."""
from src.assembler import parse_line, assemble_instruction

def test_load_instruction():
    """Проверка теста из спецификации для команды load."""
    instr = parse_line("load 14 206")
    result = assemble_instruction(instr)
    expected = bytes([0x5F, 0xEE, 0x0C, 0x00, 0x00, 0x00])
    assert result == expected

def test_write_instruction():
    """Проверка теста из спецификации для команды write."""
    instr = parse_line("write 8 783")
    result = assemble_instruction(instr)
    expected = bytes([0xD8, 0xF8, 0x30, 0x00, 0x00, 0x00])
    assert result == expected