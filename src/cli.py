"""Интерфейс командной строки для работы с УВМ."""
import argparse
from src.assembler import parse_file, assemble_instruction
from src.interpreter import Memory, Interpreter

def handle_assemble(args):
    """Логика ассемблирования."""
    instructions = parse_file(args.input)
    binary_code = b""
    
    print(f"Ассемблировано команд: {len(instructions)}")
    
    for instr in instructions:
        instr_bytes = assemble_instruction(instr)
        binary_code += instr_bytes
        
        if args.test:
            print(f"Поля: A={instr.opcode}, Операнды: {instr.operands}")
            hex_bytes = ", ".join([f"0x{b:02X}" for b in instr_bytes])
            print(f"Байты: {hex_bytes}\n")
            
    if not args.test:
        with open(args.output, "wb") as f:
            f.write(binary_code)
        print(f"Результат сохранен в {args.output}")

def handle_run(args):
    """Логика интерпретации."""
    with open(args.input, "rb") as f:
        binary_data = f.read()
        
    memory = Memory()
    interpreter = Interpreter(memory)
    interpreter.run(binary_data)
    
    out_file = args.output or "dump.xml"
    memory.dump_to_xml(args.start, args.end, out_file)
    print(f"Дамп памяти сохранен в {out_file}")

def main():
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (Вариант 24)")
    parser.add_argument("command", choices=["assemble", "run"], help="Команда")
    parser.add_argument("input", help="Путь к файлу")
    
    parser.add_argument("output", nargs='?', help="Выходной файл (для assemble)")
    parser.add_argument("--test", action="store_true", help="Режим тестирования")
    parser.add_argument("--start", type=int, default=0, help="Начало дампа")
    parser.add_argument("--end", type=int, default=10, help="Конец дампа")
    
    args = parser.parse_args()
    
    if args.command == "assemble":
        handle_assemble(args)
    elif args.command == "run":
        handle_run(args)

if __name__ == "__main__":
    main()