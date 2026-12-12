"""Единая память команд и данных и выгрузка её содержимого в XML."""

import xml.etree.ElementTree as xml

from .instruction import ADDRESS_BITS

MEMORY_SIZE = 1 << ADDRESS_BITS
ZERO = 0


def check_address(address):
    """Проверяет, что адрес помещается в адресное пространство."""
    if not ZERO <= address < MEMORY_SIZE:
        raise ValueError(f"Адрес {address} вне диапазона 0..{MEMORY_SIZE - 1}")


class Memory:
    """Хранит записанные ячейки. Остальные ячейки равны нулю."""

    def __init__(self, binary):
        self.cells = dict(enumerate(binary))

    def read(self, address):
        """Возвращает значение по адресу."""
        check_address(address)
        return self.cells.get(address, ZERO)

    def write(self, address, value):
        """Записывает значение в общую память."""
        check_address(address)
        self.cells[address] = value

    def fetch(self, address, size):
        """Считывает байты команды из той же памяти, что и данные."""
        try:
            return bytes(self.read(index) for index in range(
                address, address + size
            ))
        except ValueError as error:
            message = "В ячейке команды найдено значение больше байта"
            raise ValueError(message) from error


def write_dump(memory, path, start, end):
    """Записывает содержимое ячеек от start до end включительно."""
    root = xml.Element("memory", start=str(start), end=str(end))
    for address in range(start, end + 1):
        cell = xml.SubElement(root, "cell", address=str(address))
        cell.text = str(memory.read(address))
    xml.indent(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    xml.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
