"""Интерфейс командной строки для работы с ассемблером УВМ."""
import argparse
from src.assembler import parse_file
def main():
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (Вариант 24)")
    parser.add_argument("command", choices=["assemble"], help="Команда")
    parser.add_argument("input", help="Путь к исходному файлу .asm")
    parser.add_argument("output", help="Путь к выходному файлу .bin")
    parser.add_argument("--test", action="store_true", help="Режим тестирования (вывод IR)")
    args = parser.parse_args()
    if args.command == "assemble":
        # Читаем и парсим файл (пока без перевода в байты)
        instructions = parse_file(args.input)
        if args.test:
            print("Внутреннее представление программы:")
            for instr in instructions:
                # Выводим формат полей, как в тестах из спецификации
                if instr.opcode in (95, 216): # load, write
                    print(f"A={instr.opcode}, B={instr.operands[0]}, C={instr.operands[1]}")
                elif instr.opcode == 39: # read
                    print(f"A={instr.opcode}, B={instr.operands[0]}, C={instr.operands[1]}, D={instr.operands[2]}")
                elif instr.opcode == 173: # sqrt
                    print(f"A={instr.opcode}, B={instr.operands[0]}, C={instr.operands[1]}")
        else:
            print(f"Успешно распарсено команд: {len(instructions)}")
if __name__ == "__main__":
    main()