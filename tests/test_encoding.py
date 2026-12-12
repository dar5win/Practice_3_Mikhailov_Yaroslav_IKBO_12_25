"""Проверки машинного представления из спецификации."""

from pathlib import Path
import unittest

from src.assembler import parse_source
from src.encoding import encode

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
SPEC_BYTES = (
    bytes.fromhex("BF 9F 03 08 00"),
    bytes.fromhex("22 82 0B 00 00"),
    bytes.fromhex("0A 25 00 00 00"),
    bytes.fromhex("99 37 00 00 00"),
)


class EncodingTest(unittest.TestCase):
    def test_instruction_bytes_match_specification(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        self.assertEqual(tuple(map(encode, parse_source(source))), SPEC_BYTES)
