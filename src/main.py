"""Командный интерфейс ассемблера."""

import argparse
from pathlib import Path

from .assembler import parse_source
from .encoding import encode


def assemble(args):
    """Создаёт бинарный файл и печатает результат ассемблирования."""
    if args.input.resolve() == args.output.resolve():
        raise ValueError("Укажи разные файлы для входа и результата")
    program = parse_source(args.input.read_text(encoding="utf-8-sig"))
    encoding = [encode(instruction) for instruction in program]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    file_size = args.output.write_bytes(b"".join(encoding))
    if args.fields:
        for instruction in program:
            print(instruction.format_fields())
    if args.test:
        for encoded in encoding:
            print(", ".join(f"0x{byte:02X}" for byte in encoded))
    print(f"Размер двоичного файла: {file_size} байт")


def add_assembler_arguments(parser):
    """Объявляет параметры ассемблирования."""
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--fields", action="store_true")
    parser.add_argument("--test", action="store_true")


def main():
    """Запускает ассемблер из терминала."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ, вариант 15")
    add_assembler_arguments(parser)
    args = parser.parse_args()
    try:
        assemble(args)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
