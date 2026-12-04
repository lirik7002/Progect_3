"""Тесты интерпретатора: xor и память."""
from src.interpreter import Machine


def test_load_and_xor() -> None:
    m = Machine()
    # Ручная загрузка: load 0, 5; load 1, 3; xor 0, 1, 2
    from src.assembler import to_ir, encode
    prog = b''
    prog += encode(to_ir({'mnem': 'load', 'args': [0, 5]}))
    prog += encode(to_ir({'mnem': 'load', 'args': [1, 3]}))
    prog += encode(to_ir({'mnem': 'xor',
                          'args': [0, 1, 2]}))
    for i in range(0, len(prog), 11):
        word = int.from_bytes(prog[i:i + 11], 'little')
        m.mem[m.pc] = word
        m.pc += 11
    m.pc = 0
    while m.step():
        pass
    assert m.mem[2] == 5 ^ 3
