"""Единая память команд и данных и выгрузка её содержимого в XML."""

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
            values = (self.read(i) for i in range(address, address + size))
            return bytes(values)
        except ValueError as error:
            message = "В ячейке команды найдено значение больше байта"
            raise ValueError(message) from error


def write_dump(memory, path, start, end):
    """Пишет XML по ячейкам от start до end включительно."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as output:
        output.write('<?xml version="1.0" encoding="utf-8"?>\n')
        output.write(f'<memory start="{start}" end="{end}">\n')
        for address in range(start, end + 1):
            value = memory.read(address)
            output.write(f'  <cell address="{address}">{value}</cell>\n')
        output.write("</memory>\n")
