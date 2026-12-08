"""Юнит-тесты для проверки работы интерпретатора."""
from src.interpreter import Memory, Interpreter
from src.isa import OPCODE_SQRT

def test_sqrt_operation():
    """Проверка правильности выполнения команды sqrt."""
    memory = Memory()
    interpreter = Interpreter(memory)
    
    input_value = 25
    address = 100
    expected_result = 5
    
    memory.data[address] = input_value
    interpreter.registers[0] = address
    
    interpreter.execute((OPCODE_SQRT, 1, 0))
    
    assert interpreter.registers[1] == expected_result

def test_memory_write_read():
    """Проверка записи и чтения из памяти."""
    memory = Memory()
    test_value = 42
    address = 100
    
    memory.data[address] = test_value
    assert memory.data[address] == test_value