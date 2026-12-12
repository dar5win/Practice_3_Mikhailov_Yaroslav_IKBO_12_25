"""Коды операций и промежуточное представление команд."""

from dataclasses import dataclass

LOAD = 191
READ = 34
WRITE = 10
AND = 153

REGISTER_BITS = 3
ADDRESS_BITS = 23
CONSTANT_BITS = 17
FIELD_WIDTHS = {
    LOAD: (CONSTANT_BITS, REGISTER_BITS),
    READ: (REGISTER_BITS, ADDRESS_BITS),
    WRITE: (REGISTER_BITS, REGISTER_BITS),
    AND: (REGISTER_BITS, REGISTER_BITS),
}


@dataclass(frozen=True)
class Instruction:
    """Значения полей A, B и C из спецификации УВМ."""

    opcode: int
    b: int
    c: int

    def __post_init__(self):
        if self.opcode not in FIELD_WIDTHS:
            raise ValueError(f"Неизвестный код операции: {self.opcode}")
        b_bits, c_bits = FIELD_WIDTHS[self.opcode]
        for field, value, bits in (("B", self.b, b_bits),
                                   ("C", self.c, c_bits)):
            if not 0 <= value < (1 << bits):
                raise ValueError(f"Поле {field}: допустимо 0..{(1 << bits)-1}")

    def format_fields(self):
        """Возвращает запись полей в формате примера из задания."""
        return f"(A={self.opcode}, B={self.b}, C={self.c})"
