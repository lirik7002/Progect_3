"""Ассемблер УВМ: текст → IR → 11-байтовый код."""
from src.isa import (
    CMD_SIZE, OP_LOAD, OP_READ, OP_WRITE, OP_XOR,
    A_SHIFT, B_SHIFT, C_SHIFT, D_SHIFT,
    A_MASK, B_MASK, C_MASK, D_MASK,
)


def parse_line(line: str) -> dict | None:
    """Разобрать строку ассемблера в IR-словарь.

    Возвращает None для пустых строк и комментариев.
    """
    line = line.split(';', 1)[0].strip()
    if not line:
        return None
    parts = line.replace(',', ' ').split()
    mnem = parts[0].lower()
    args = [int(x, 0) for x in parts[1:]]
    return {'mnem': mnem, 'args': args}


def to_ir(cmd: dict) -> dict:
    """Преобразовать разобранную команду в IR с полями A/B/C/D."""
    m = cmd['mnem']
    a = cmd['args']
    if m == 'load':
        return {'A': OP_LOAD, 'B': a[0], 'C': a[1], 'D': 0}
    if m == 'read':
        return {'A': OP_READ, 'B': a[0], 'C': a[1], 'D': 0}
    if m == 'write':
        return {'A': OP_WRITE, 'B': a[0], 'C': a[1], 'D': a[2]}
    if m == 'xor':
        return {'A': OP_XOR, 'B': a[0], 'C': a[1], 'D': a[2]}
    raise ValueError(f'unknown mnemonic: {m}')


def encode(ir: dict) -> bytes:
    """IR-словарь → 11 байт (little-endian 88-битное слово)."""
    word = 0
    word |= (ir['A'] & A_MASK) << A_SHIFT
    word |= (ir['B'] & B_MASK) << B_SHIFT
    word |= (ir['C'] & C_MASK) << C_SHIFT
    word |= (ir['D'] & D_MASK) << D_SHIFT
    return word.to_bytes(CMD_SIZE, 'little')


def assemble(src: str, bin_path: str, test_mode: bool = False) -> None:
    """Собрать текстовый файл в бинарный.

    В test_mode печатает поля и байты каждой команды.
    """
    with open(src, encoding='utf-8') as f:
        lines = f.readlines()
    with open(bin_path, 'wb') as out:
        for ln in lines:
            parsed = parse_line(ln)
            if parsed is None:
                continue
            ir = to_ir(parsed)
            data = encode(ir)
            out.write(data)
            if test_mode:
                _print_ir(ir)
                _print_bytes(data)


def _print_ir(ir: dict) -> None:
    """Печать IR-полей в формате спецификации."""
    print(f"A={ir['A']}, B={ir['B']}, "
          f"C={ir['C']}, D={ir['D']}")


def _print_bytes(data: bytes) -> None:
    """Печать байтов в hex-формате."""
    print(' '.join(f'0x{b:02X}' for b in data))
