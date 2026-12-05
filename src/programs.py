"""Готовые программы УВМ варианта №2 для этапов 3–5."""

from src.isa import OP_LOAD, OP_READ, OP_WRITE, OP_XOR, OP_HALT, DATA_BASE


def _cmd(a: int, b: int, c: int, d: int) -> dict:
    """Собрать IR-словарь команды с полями A, B, C, D."""
    return {'A': a, 'B': b, 'C': c, 'D': d}


def prog_copy_array() -> list[dict]:
    """Программа копирования массива из 5 чисел с адреса 1000 на 1100."""
    p = []
    src_base = DATA_BASE
    dst_base = DATA_BASE + 100

    p.append(_cmd(OP_LOAD, 0, src_base, 0))
    p.append(_cmd(OP_LOAD, 1, dst_base, 0))

    for _ in range(5):
        p.append(_cmd(OP_READ, 0, 1, 0))
        p.append(_cmd(OP_WRITE, 0, 1, 0))
        p.append(_cmd(OP_WRITE, 1, 1, 1))

    p.append(_cmd(OP_HALT, 0, 0, 0))
    return p


def prog_xor_demo() -> list[dict]:
    """Программа демонстрации бинарной операции XOR над двумя числами."""
    p = []
    base = DATA_BASE

    p.append(_cmd(OP_LOAD, base, 5, 0))
    p.append(_cmd(OP_LOAD, base + 1, 3, 0))
    p.append(_cmd(OP_XOR, base, base + 1, base + 2))

    p.append(_cmd(OP_HALT, 0, 0, 0))
    return p


def prog_bswap_vector() -> list[dict]:
    """Программа применения операции к вектору длины 10."""
    p = []
    base_in = DATA_BASE
    base_out = DATA_BASE + 20

    p.append(_cmd(OP_LOAD, 0, base_in, 0))
    p.append(_cmd(OP_LOAD, 1, base_out, 0))
    p.append(_cmd(OP_LOAD, 2, 0xFFFFFFFF, 0))

    for _ in range(10):
        p.append(_cmd(OP_XOR, 0, 2, 1))
        p.append(_cmd(OP_WRITE, 0, 1, 0))
        p.append(_cmd(OP_WRITE, 1, 1, 1))

    p.append(_cmd(OP_HALT, 0, 0, 0))
    return p
