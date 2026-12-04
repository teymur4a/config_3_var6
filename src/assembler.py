"""Преобразование алгебраической записи в команды УВМ."""

import argparse
from pathlib import Path
import re

from src.isa import ADDRESS_BITS, CONSTANT_BITS, Instruction, Opcode, encode

NUMBER = r"([0-9]+)"
MEMORY = rf"mem\s*\[\s*{NUMBER}\s*\]"
PATTERNS = (
    (rf"acc\s*=\s*{NUMBER}", Opcode.LOAD_CONST, CONSTANT_BITS),
    (rf"acc\s*=\s*{MEMORY}", Opcode.LOAD, ADDRESS_BITS),
    (rf"{MEMORY}\s*=\s*acc", Opcode.STORE, ADDRESS_BITS),
    (rf"acc\s*=\s*acc\s*<<\s*{MEMORY}", Opcode.SHIFT_LEFT, ADDRESS_BITS),
)


def parse_instruction(line: str) -> Instruction:
    """Разобрать одну команду и проверить ширину операнда."""
    for pattern, opcode, width in PATTERNS:
        match = re.fullmatch(pattern, line)
        if match:
            operand = int(match[1])
            if operand >= 1 << width:
                limit = (1 << width) - 1
                raise ValueError(f"операнд должен быть от 0 до {limit}")
            return Instruction(opcode, operand)
    raise ValueError(f"неизвестная команда: {line}")


def parse_program(source: str) -> list[Instruction]:
    """Разобрать программу, сохранив номера строк в диагностике."""
    instructions = []
    for number, line in enumerate(source.splitlines(), start=1):
        command = line.partition("#")[0].strip()
        if command:
            try:
                instructions.append(parse_instruction(command))
            except ValueError as error:
                raise ValueError(f"строка {number}: {error}") from error
    return instructions


def main() -> None:
    """Обработать параметры CLI ассемблера."""
    parser = argparse.ArgumentParser(description="Ассемблер варианта 6")
    parser.add_argument("source", type=Path, help="исходный файл")
    parser.add_argument("output", type=Path, help="выходной бинарный файл")
    parser.add_argument(
        "--test", action="store_true", help="вывести байты команд"
    )
    args = parser.parse_args()
    try:
        commands = parse_program(args.source.read_text(encoding="utf-8-sig"))
        encoded = [encode(command) for command in commands]
        args.output.write_bytes(b"".join(encoded))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")
    print(f"Ассемблировано команд: {len(commands)}")
    if args.test:
        for word in encoded:
            print(", ".join(f"0x{byte:02X}" for byte in word))


if __name__ == "__main__":
    main()
