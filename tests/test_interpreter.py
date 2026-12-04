"""Проверки исполнения собранных программ."""

import unittest

from src.assembler import parse_program
from src.interpreter import Machine
from src.isa import encode
from test_assembler import EXAMPLES


def run_source(source: str) -> Machine:
    """Собрать и выполнить текст программы."""
    machine = Machine(b"".join(map(encode, parse_program(source))))
    machine.run()
    return machine


def run_example(name: str) -> Machine:
    """Выполнить программу из каталога примеров."""
    return run_source((EXAMPLES / name).read_text(encoding="utf-8"))


class InterpreterTests(unittest.TestCase):
    """Проверки состояния памяти после выполнения."""

    def test_array_copy(self):
        machine = run_example("copy.asm")
        expected = [12, 0, 5, 17, 33]
        self.assertEqual(list(machine.dump(100, 104).values()), expected)
        self.assertEqual(list(machine.dump(105, 109).values()), expected)

    def test_shared_memory(self):
        machine = run_source("acc = 47\nmem[2] = acc\nacc = 0")
        self.assertEqual(machine.acc, 5)
        self.assertEqual(machine.dump(2, 3), {2: 47, 3: 0})

    def test_invalid_machine_code(self):
        with self.assertRaisesRegex(ValueError, "кратна"):
            Machine(b"\x07")
        with self.assertRaisesRegex(ValueError, "резервные биты"):
            Machine(bytes.fromhex("04000008")).run()

    def test_shift_example(self):
        machine = run_example("shift.asm")
        self.assertEqual(machine.dump(101, 101), {101: 40})

    def test_vector_examples(self):
        expected_vectors = (
            [1, 4, 12, 32, 80],
            [0, 56, 52, 42, 31],
            [2147483648, 0, 0, 0, 0],
        )
        for index, expected in enumerate(expected_vectors, start=1):
            with self.subTest(example=index):
                machine = run_example(f"vector_{index}.asm")
                result = list(machine.dump(110, 114).values())
                self.assertEqual(result, expected)
