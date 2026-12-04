"""Описание полей инструкции УВМ."""

from enum import IntEnum
from typing import NamedTuple

OPCODE_BITS = 3
ADDRESS_BITS = 24
CONSTANT_BITS = 29
WORD_BYTES = 4


class Opcode(IntEnum):
    """Значения поля A из спецификации."""

    LOAD_CONST = 7
    LOAD = 4
    STORE = 2
    SHIFT_LEFT = 3


class Instruction(NamedTuple):
    """Промежуточное представление команды."""

    opcode: Opcode
    operand: int


def encode(instruction: Instruction) -> bytes:
    """Упаковать поля в четыре байта в порядке little-endian."""
    word = (instruction.operand << OPCODE_BITS) | instruction.opcode
    return word.to_bytes(WORD_BYTES, "little")


def decode(word: int) -> Instruction:
    """Извлечь код операции и операнд, проверив резервные биты."""
    opcode = Opcode(word & ((1 << OPCODE_BITS) - 1))
    operand = word >> OPCODE_BITS
    if opcode != Opcode.LOAD_CONST and operand >= 1 << ADDRESS_BITS:
        raise ValueError("ненулевые резервные биты команды")
    return Instruction(opcode, operand)
