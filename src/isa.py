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
