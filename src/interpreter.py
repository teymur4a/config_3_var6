"""Выполнение машинного кода и сохранение дампа памяти УВМ."""

import argparse
import json
from pathlib import Path

from src.isa import ADDRESS_BITS, WORD_BYTES, Instruction, Opcode, decode

MEMORY_SIZE = 1 << ADDRESS_BITS
WORD_BITS = WORD_BYTES * 8
WORD_MASK = (1 << WORD_BITS) - 1


class Machine:
    """УВМ с аккумулятором и общей словной памятью команд и данных."""

    def __init__(self, program: bytes):
        if len(program) % WORD_BYTES:
            raise ValueError("длина бинарного файла должна быть кратна 4")
        self.program_size = len(program) // WORD_BYTES
        if self.program_size > MEMORY_SIZE:
            raise ValueError("программа не помещается в память")
        self.acc = 0
        self.memory = {
            address: int.from_bytes(
                program[offset:offset + WORD_BYTES], "little"
            )
            for address, offset in enumerate(range(0, len(program), WORD_BYTES))
        }

    def execute(self, command: Instruction) -> None:
        """Выполнить одну команду."""
        opcode, operand = command
        if opcode == Opcode.LOAD_CONST:
            self.acc = operand
        elif opcode == Opcode.LOAD:
            self.acc = self.memory.get(operand, 0)
        elif opcode == Opcode.STORE:
            self.memory[operand] = self.acc
        elif opcode == Opcode.SHIFT_LEFT:
            count = self.memory.get(operand, 0)
            self.acc = (
                0 if count >= WORD_BITS else (self.acc << count) & WORD_MASK
            )

    def run(self) -> None:
        """Последовательно читать команды из общей памяти и выполнять их."""
        for address in range(self.program_size):
            try:
                self.execute(decode(self.memory[address]))
            except ValueError as error:
                raise ValueError(f"адрес команды {address}: {error}") from error

    def dump(self, start: int, end: int) -> dict[int, int]:
        """Скопировать ячейки из диапазона с включёнными границами."""
        if not 0 <= start <= end < MEMORY_SIZE:
            raise ValueError(f"ожидается диапазон от 0 до {MEMORY_SIZE - 1}")
        return {
            address: self.memory.get(address, 0)
            for address in range(start, end + 1)
        }


def main() -> None:
    """Прочитать бинарный файл и записать дамп в JSON."""
    parser = argparse.ArgumentParser(description="Интерпретатор варианта 6")
    parser.add_argument("program", type=Path, help="бинарный файл")
    parser.add_argument("output", type=Path, help="JSON-дамп памяти")
    parser.add_argument("start", type=int, help="начальный адрес")
    parser.add_argument("end", type=int, help="конечный адрес включительно")
    args = parser.parse_args()
    try:
        machine = Machine(args.program.read_bytes())
        machine.run()
        dump = machine.dump(args.start, args.end)
        text = json.dumps(dump, indent=2) + "\n"
        args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
