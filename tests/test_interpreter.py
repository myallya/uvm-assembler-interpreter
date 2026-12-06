"""Юнит-тесты для проверки работы интерпретатора."""
from src.interpreter import Memory, Interpreter
from src.isa import OPCODE_LOAD, OPCODE_SQRT

def test_sqrt_operation():
    """Проверка правильности выполнения команды sqrt."""
    memory = Memory()
    interpreter = Interpreter(memory)
    # Кладем 25 в память по адресу 100
    memory.data[100] = 25
    # Кладем адрес (100) в регистр 0
    interpreter.registers[0] = 100
    # Выполняем sqrt: берем адрес из регистра 0, результат кладем в регистр 1
    interpreter.execute((OPCODE_SQRT, 1, 0))
    # Результат (5) должен лежать в регистре 1
    assert interpreter.registers[1] == 5

def test_memory_write_read():
    """Проверка записи и чтения из памяти."""
    memory = Memory()
    memory.data[100] = 42
    assert memory.data[100] == 42