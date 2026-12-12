"""Командный интерфейс ассемблера и интерпретатора."""

import argparse
from pathlib import Path

from .assembler import parse_number, parse_source
from .encoding import encode
from .machine import Machine
from .memory import check_address, write_dump


def assemble(args):
    """Создаёт бинарный файл и печатает результат ассемблирования."""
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


def interpret(args):
    """Выполняет бинарную программу и записывает дамп памяти."""
    start, end = args.range
    check_address(start)
    check_address(end)
    if end < start:
        raise ValueError("Конец диапазона меньше начала")
    machine = Machine(args.input.read_bytes())
    machine.run()
    write_dump(machine.memory, args.output, start, end)
    print(f"Дамп памяти [{start}..{end}]: {args.output}")


def build_parser():
    """Объявляет режимы работы и их параметры."""
    parser = argparse.ArgumentParser(description="УВМ, вариант 15")
    commands = parser.add_subparsers(dest="command", required=True)

    assembly = commands.add_parser("assemble", help="собрать исходник")
    assembly.add_argument("--input", type=Path, required=True, help="ASM")
    assembly.add_argument("--output", type=Path, required=True, help="BIN")
    assembly.add_argument("--fields", action="store_true", help="поля A, B, C")
    assembly.add_argument("--test", action="store_true", help="байты команд")
    assembly.set_defaults(action=assemble)

    execution = commands.add_parser("run", help="выполнить машинный код")
    execution.add_argument("--input", type=Path, required=True, help="BIN")
    execution.add_argument("--output", type=Path, required=True, help="XML")
    execution.add_argument(
        "--range", nargs=2, required=True, type=parse_number,
        metavar=("START", "END"), help="диапазон адресов включительно",
    )
    execution.set_defaults(action=interpret)
    return parser


def main():
    """Запускает выбранную команду и сообщает об ошибках ввода."""
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.input.resolve() == args.output.resolve():
            raise ValueError("Укажи разные файлы для входа и результата")
        args.action(args)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
