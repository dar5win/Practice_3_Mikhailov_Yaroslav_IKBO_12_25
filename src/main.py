"""Командный интерфейс ассемблера."""

import argparse
from pathlib import Path

from .assembler import parse_source


def main():
    """Читает исходник и выводит промежуточное представление."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ, вариант 15")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    try:
        program = parse_source(args.input.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")
    if args.test:
        for instruction in program:
            print(instruction.format_fields())
    else:
        print(f"Разобрано команд: {len(program)}")


if __name__ == "__main__":
    main()
