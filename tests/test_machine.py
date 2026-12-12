"""Проверки интерпретатора, общей памяти и XML."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import xml.etree.ElementTree as xml

from src.assembler import parse_source
from src.encoding import encode
from src.machine import Machine
from src.memory import write_dump

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def execute(source):
    """Собирает и выполняет ассемблерную программу для проверки."""
    binary = b"".join(map(encode, parse_source(source)))
    machine = Machine(binary)
    machine.run()
    return machine


class MachineTest(unittest.TestCase):
    def test_array_copy_and_xml(self):
        source = (EXAMPLES / "copy.asm").read_text(encoding="utf-8")
        machine = execute(source)
        self.assertEqual([machine.memory.read(i) for i in range(256, 259)],
                         [15, 32, 131071])
        with TemporaryDirectory() as output:
            path = Path(output) / "dump.xml"
            write_dump(machine.memory, path, 300, 303)
            root = xml.parse(path).getroot()
        self.assertEqual(root.attrib, {"start": "300", "end": "303"})
        actual = [(cell.attrib["address"], cell.text) for cell in root]
        self.assertEqual(actual, [
            ("300", "15"), ("301", "32"), ("302", "131071"), ("303", "0"),
        ])

    def test_data_operations_can_read_and_modify_code(self):
        machine = execute(
            "r1 = mem[0]\nr2 = 21\nr3 = 9\nmem[r2] = r3\nr4 = 1"
        )
        self.assertEqual(machine.registers[1], 34)
        self.assertEqual(machine.registers[4], 9)

    def test_rejects_malformed_program(self):
        with self.assertRaises(ValueError):
            Machine(b"\x00")
        with self.assertRaisesRegex(ValueError, "Адрес команды 0"):
            Machine(bytes(5)).run()
