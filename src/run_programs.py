"""Запуск встроенных программ с печатью дампа."""
import sys

from src.interpreter import Machine
from src.programs import (
    prog_copy_array,
    prog_xor_demo,
    prog_bswap_vector,
)
from src.isa import CMD_SIZE


def load_words(m: Machine, words: list[dict]) -> None:
    """Записать IR-команды в память машины подряд."""
    from src.assembler import encode
    pc = 0
    for w in words:
        m.mem[pc] = int.from_bytes(encode(w), 'little')
        pc += CMD_SIZE
    m.pc = 0


def load_data(m: Machine, base: int,
              values: list[int]) -> None:
    """Записать данные в память."""
    for i, v in enumerate(values):
        m.mem[base + i] = v


def show(m: Machine, lo: int, hi: int) -> None:
    """Печать диапазона памяти."""
    for a in range(lo, hi):
        print(f'{a:>6}: {m.mem[a]}')


def main() -> None:
    """Демонстрация всех трёх программ."""
    which = sys.argv[1] if len(sys.argv) > 1 else 'xor'

    if which == 'copy':
        m = Machine()
        load_data(m, 100, [10, 20, 30, 40, 50])
        load_words(m, prog_copy_array())
        while m.step():
            pass
        show(m, 100, 105)
        show(m, 200, 205)

    elif which == 'xor':
        m = Machine()
        load_words(m, prog_xor_demo())
        while m.step():
            pass
        show(m, 0, 3)

    elif which == 'vector':
        m = Machine()
        load_data(m, 100, list(range(1, 11)))
        load_words(m, prog_bswap_vector())
        while m.step():
            pass
        show(m, 100, 110)
        show(m, 200, 210)

    else:
        print(f'unknown program: {which}')


if __name__ == '__main__':
    main()
