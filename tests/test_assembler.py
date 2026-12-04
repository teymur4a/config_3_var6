"""Проверки промежуточного представления ассемблера."""

from pathlib import Path
import unittest

from src.assembler import parse_program
from src.isa import encode

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class AssemblerTests(unittest.TestCase):
    """Проверки команд из спецификации и входного текста."""

    def test_spec_fields(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        self.assertEqual(
            parse_program(source), [(7, 362), (4, 310), (2, 46), (3, 818)]
        )

    def test_whitespace_and_comments(self):
        source = "# заголовок\n\nacc=5 # число"
        self.assertEqual(parse_program(source), [(7, 5)])

    def test_invalid_operands_and_syntax(self):
        for command in ("acc = -1", "acc = 536870912", "mem[16777216] = acc"):
            with self.subTest(command=command):
                with self.assertRaisesRegex(ValueError, "строка 2"):
                    parse_program("\n" + command)


    def test_spec_bytes(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        machine_code = b"".join(map(encode, parse_program(source)))
        self.assertEqual(
            machine_code, bytes.fromhex("570b0000 b4090000 72010000 93190000")
        )
