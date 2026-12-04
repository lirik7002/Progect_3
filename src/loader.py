"""Сборка программы с данными и заголовком размера."""
from src.isa import CMD_SIZE


def emit_data(mem: list[int], addr: int,
              values: list[int]) -> None:
    """Записать список значений в память по адресу addr."""
    for i, v in enumerate(values):
        mem[addr + i] = v


def emit_program(mem: list[int], start: int,
                 words: list[int]) -> int:
    """Записать слова команд в память. Вернуть адрес конца."""
    pos = start
    for w in words:
        mem[pos] = w
        pos += 1
    return pos
