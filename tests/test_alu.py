"""Проверки побитового И."""

from pathlib import Path
import unittest

from src.assembler import parse_source
from src.encoding import encode
from src.machine import Machine

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class AluTest(unittest.TestCase):
    def test_and_writes_result_to_memory(self):
        source_file = EXAMPLES / "and.asm"
        source = source_file.read_text(encoding="utf-8")
        machine = Machine(b"".join(map(encode, parse_source(source))))
        machine.run()
        self.assertEqual(machine.memory.read(400), 8)
        self.assertEqual(machine.registers[1], 8)
        self.assertEqual(machine.registers[2], 10)
