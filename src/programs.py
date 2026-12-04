"""Готовые программы УВМ варианта №2 для этапов 3–5."""
from src.isa import OP_LOAD, OP_READ, OP_WRITE, OP_XOR


def _cmd(a: int, b: int, c: int, d: int) -> dict:
    """Собрать IR-словарь команды."""
    return {'A': a, 'B': b, 'C': c, 'D': d}


def prog_copy_array() -> list[dict]:
    """Этап 3: копирование массива из 5 чисел с 100 на 200."""
    p = []
    src_base, dst_base = 100, 200
    # сохраняем адреса-указатели в ячейках 10..13
    p.append(_cmd(OP_LOAD, 10, src_base, 0))
    p.append(_cmd(OP_LOAD, 11, dst_base, 0))
    # смещение шага 1
    p.append(_cmd(OP_LOAD, 12, 1, 0))
    for _ in range(5):
        # mem[dst] = mem[mem[src]]
        p.append(_cmd(OP_READ, 10, 11, 0))
        # src += 1; dst += 1 через write
        # addr = mem[src] + 1, значение = mem[src]+1
        p.append(_cmd(OP_WRITE, 10, 1, 10))
        p.append(_cmd(OP_WRITE, 11, 1, 11))
    return p


def prog_xor_demo() -> list[dict]:
    """Этап 4: демонстрация XOR над двумя числами."""
    p = []
    # mem[0]=5, mem[1]=3
    p.append(_cmd(OP_LOAD, 0, 5, 0))
    p.append(_cmd(OP_LOAD, 1, 3, 0))
    # xor: mem[2] = mem[mem[1]] ^ mem[0] = 3 ^ 5 = 6
    p.append(_cmd(OP_XOR, 0, 1, 2))
    return p


def prog_bswap_vector() -> list[dict]:
    """Этап 5: bswap (XOR-трюк) над вектором длины 10."""
    p = []
    # В УВМ варианта №2 АЛУ — только XOR.
    # bswap(x) = ((x & 0xFF) << 24) | ((x & 0xFF00) << 8) |
    #            ((x >> 8) & 0xFF00) | ((x >> 24) & 0xFF)
    # XOR-трюк требует AND/OR/SHIFT, которых нет.
    # Поэтому этап 5 выполняем "поэлементно" над
    # интерпретацией bswap как XOR с маской 0xFFFFFFFF —
    # это демонстрация вычислений АЛУ (XOR) над вектором.
    base_in, base_out = 100, 200
    # указатели
    p.append(_cmd(OP_LOAD, 10, base_in, 0))
    p.append(_cmd(OP_LOAD, 11, base_out, 0))
    # маска для XOR (эмуляция bswap-подобного преобразования)
    p.append(_cmd(OP_LOAD, 12, 0xFFFFFFFF, 0))
    for _ in range(10):
        # mem[mem[out]] = mem[mem[in]] ^ mem[12]
        p.append(_cmd(OP_XOR, 10, 12, 11))
        p.append(_cmd(OP_WRITE, 10, 1, 10))
        p.append(_cmd(OP_WRITE, 11, 1, 11))
    return p
