"""Цикл интерпретации и регистры УВМ."""

from .encoding import INSTRUCTION_SIZE, decode
from .instruction import AND, LOAD, READ, REGISTER_BITS, WRITE
from .memory import MEMORY_SIZE, Memory


class Machine:
    """Выполняет команды из общей памяти, начиная с нулевого адреса."""

    def __init__(self, binary):
        if not binary or len(binary) % INSTRUCTION_SIZE:
            raise ValueError("Размер программы должен быть кратен 5 байтам")
        if len(binary) > MEMORY_SIZE:
            raise ValueError("Программа не помещается в память")
        self.memory = Memory(binary)
        self.registers = [0] * (1 << REGISTER_BITS)
        self.program_size = len(binary)

    def run(self):
        """Извлекает из памяти, декодирует и выполняет каждую команду."""
        handlers = {
            LOAD: self.load,
            READ: self.read,
            WRITE: self.write,
            AND: self.bitwise_and,
        }
        for address in range(0, self.program_size, INSTRUCTION_SIZE):
            try:
                encoded = self.memory.fetch(address, INSTRUCTION_SIZE)
                command = decode(encoded)
                handlers[command.opcode](command)
            except ValueError as error:
                message = f"Адрес команды {address}: {error}"
                raise ValueError(message) from error

    def load(self, command):
        """Загружает константу B в регистр C."""
        self.registers[command.c] = command.b

    def read(self, command):
        """Читает память по адресу C в регистр B."""
        self.registers[command.b] = self.memory.read(command.c)

    def write(self, command):
        """Записывает регистр C по адресу из регистра B."""
        address = self.registers[command.b]
        self.memory.write(address, self.registers[command.c])

    def bitwise_and(self, command):
        """Выполняет побитовое И регистров B и C с результатом в B."""
        self.registers[command.b] &= self.registers[command.c]
