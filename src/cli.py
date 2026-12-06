"""Интерфейс командной строки для работы с ассемблером УВМ."""
import argparse
from src.assembler import parse_file, assemble_instruction
def main():
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (Вариант 24)")
    parser.add_argument("command", choices=["assemble"], help="Команда")
    parser.add_argument("input", help="Путь к исходному файлу .asm")
    parser.add_argument("output", help="Путь к выходному файлу .bin")
    parser.add_argument("--test", action="store_true", help="Режим тестирования") 
    args = parser.parse_args()
    if args.command == "assemble":
        instructions = parse_file(args.input)
        binary_code = b""
        print(f"Ассемблировано команд: {len(instructions)}")
        for instr in instructions:
            # Переводим в байты
            instr_bytes = assemble_instruction(instr)
            binary_code += instr_bytes
            if args.test:
                # Выводим IR (как в Этапе 1)
                print(f"Поля: A={instr.opcode}, Операнды: {instr.operands}")
                # Выводим байты в формате из спецификации (0xXX)
                hex_bytes = ", ".join([f"0x{b:02X}" for b in instr_bytes])
                print(f"Байты: {hex_bytes}\n")
        if not args.test:
            with open(args.output, "wb") as f:
                f.write(binary_code)
            print(f"Результат сохранен в {args.output}")

if __name__ == "__main__":
    main()