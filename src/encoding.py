"""Двоичное представление команд варианта 15."""

from .instruction import FIELD_WIDTHS

INSTRUCTION_SIZE = 5
OPCODE_BITS = 8


def encode(instruction):
    """Упаковывает поля команды в пять байтов с младшего байта."""
    b_bits, _ = FIELD_WIDTHS[instruction.opcode]
    word = instruction.opcode
    word |= instruction.b << OPCODE_BITS
    word |= instruction.c << (OPCODE_BITS + b_bits)
    return word.to_bytes(INSTRUCTION_SIZE, byteorder="little")
