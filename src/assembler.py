"""Разбор алгебраического синтаксиса варианта 15."""

import re

from .instruction import AND, LOAD, READ, WRITE, Instruction

REGISTER = r"r([0-9]+)"
PASSTHROUGH_REGISTER = r"r(?:[0-9]+)"
NUMBER = r"(0[xX][0-9a-fA-F]+|[0-9]+)"
PATTERNS = (
    (LOAD, re.compile(rf"{REGISTER}\s*=\s*{NUMBER}")),
    (READ, re.compile(rf"{REGISTER}\s*=\s*mem\[\s*{NUMBER}\s*\]")),
    (WRITE, re.compile(rf"mem\[\s*{REGISTER}\s*\]\s*=\s*{REGISTER}")),
    (
        AND,
        re.compile(
            rf"{REGISTER}\s*=\s*({PASSTHROUGH_REGISTER})\s*&\s*{REGISTER}"
        ),
    ),
)


def parse_number(value):
    """Читает десятичное или шестнадцатеричное целое."""
    base = 16 if value.lower().startswith("0x") else 10
    return int(value, base)


def parse_line(line):
    """Преобразует одну строку ассемблера в команду УВМ."""
    for opcode, pattern in PATTERNS:
        match = pattern.fullmatch(line)
        if match:
            operands = match.groups()
            first = parse_number(operands[0])
            second = parse_number(operands[-1])
            if opcode == LOAD:
                return Instruction(LOAD, second, first)
            if opcode == AND and first != int(operands[1][1:]):
                raise ValueError("Результат И записывается в первый регистр")
            return Instruction(opcode, first, second)
    raise ValueError("Неизвестная команда или неверные операнды")


def parse_source(source):
    """Разбирает программу и добавляет номер строки к ошибке синтаксиса."""
    instructions = []
    for line_number, raw_line in enumerate(source.splitlines(), start=1):
        line = raw_line.split("#", 1)[0].strip()
        if line:
            try:
                instructions.append(parse_line(line))
            except ValueError as error:
                raise ValueError(f"Строка {line_number}: {error}") from error
    if not instructions:
        raise ValueError("В исходнике нет команд")
    return instructions
