"""Проверки промежуточного представления и синтаксиса."""

from pathlib import Path
import unittest

from src.assembler import parse_source

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class AssemblerTest(unittest.TestCase):
    def test_specification_fields(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        fields = [command.format_fields() for command in parse_source(source)]
        self.assertEqual(fields, [
            "(A=191, B=927, C=4)",
            "(A=34, B=2, C=368)",
            "(A=10, B=5, C=4)",
            "(A=153, B=7, C=6)",
        ])

    def test_syntax_error_reports_line(self):
        with self.assertRaisesRegex(ValueError, "Строка 2"):
            parse_source("r1 = 2\nr1 = r2 & r3")

    def test_operand_ranges(self):
        for source in ("r8 = 0", "r0 = 131072", "r0 = mem[8388608]"):
            with self.subTest(source=source), self.assertRaises(ValueError):
                parse_source(source)

    def test_whitespace_comments_and_hex(self):
        result = parse_source("# test\n  r4=0x39F # 927\n")
        self.assertEqual(result[0].format_fields(), "(A=191, B=927, C=4)")
