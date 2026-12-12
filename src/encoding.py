"""Двоичное представление команд варианта 15."""

from .instruction import FIELD_WIDTHS, Instruction

INSTRUCTION_SIZE = 5
OPCODE_BITS = 8
OPCODE_MASK = (1 << OPCODE_BITS) - 1


def encode(instruction):
    """Упаковывает поля команды в пять байтов с младшего байта."""
    b_bits, _ = FIELD_WIDTHS[instruction.opcode]
    word = instruction.opcode
    word |= instruction.b << OPCODE_BITS
    word |= instruction.c << (OPCODE_BITS + b_bits)
    return word.to_bytes(INSTRUCTION_SIZE, byteorder="little")


def decode(encoded):
    """Извлекает поля команды и проверяет зарезервированные биты."""
    if len(encoded) != INSTRUCTION_SIZE:
        raise ValueError(f"Команда должна занимать {INSTRUCTION_SIZE} байт")
    word = int.from_bytes(encoded, byteorder="little")
    opcode = word & OPCODE_MASK
    if opcode not in FIELD_WIDTHS:
        raise ValueError(f"Неизвестный код операции: {opcode}")
    b_bits, c_bits = FIELD_WIDTHS[opcode]
    b = (word >> OPCODE_BITS) & ((1 << b_bits) - 1)
    c_shift = OPCODE_BITS + b_bits
    c = (word >> c_shift) & ((1 << c_bits) - 1)
    if word >> (c_shift + c_bits):
        raise ValueError("Зарезервированные биты команды должны быть нулями")
    return Instruction(opcode, b, c)
