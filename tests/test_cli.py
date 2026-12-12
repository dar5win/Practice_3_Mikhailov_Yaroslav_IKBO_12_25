"""Сквозные проверки сборки, выполнения и XML-результата."""

import subprocess
import sys
import unittest
import xml.etree.ElementTree as xml
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
VECTOR_RESULTS = {
    "vector_1": [0, 2, 2, 4, 4],
    "vector_2": [6, 0, 0, 2, 2],
    "vector_3": [0, 6, 6, 0, 6],
}


def run_cli(*arguments, check=True):
    """Вызывает обе команды так же, как при запуске из терминала."""
    return subprocess.run(
        [sys.executable, "-m", "src.main", *arguments],
        cwd=ROOT, capture_output=True, check=check,
    )


class CliTest(unittest.TestCase):
    def test_vectors_are_modified_in_place(self):
        for name, expected in VECTOR_RESULTS.items():
            with self.subTest(program=name), TemporaryDirectory() as folder:
                binary = Path(folder) / "program.bin"
                dump = Path(folder) / "dump.xml"
                source = ROOT / "examples" / f"{name}.asm"
                run_cli("assemble", "--input", source,
                        "--output", binary)
                run_cli("run", "--input", binary, "--output", dump,
                        "--range", "512", "516")
                cells = xml.parse(dump).getroot().findall("cell")
                self.assertEqual([int(cell.text) for cell in cells], expected)
                addresses = [int(cell.attrib["address"]) for cell in cells]
                self.assertEqual(addresses, list(range(512, 517)))

    def test_invalid_range_leaves_no_output(self):
        with TemporaryDirectory() as folder:
            binary = Path(folder) / "program.bin"
            dump = Path(folder) / "dump.xml"
            binary.write_bytes(bytes.fromhex("BF 9F 03 08 00"))
            result = run_cli("run", "--input", binary, "--output", dump,
                             "--range", "516", "512", check=False)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(dump.exists())
