"""Тесты встроенных программ."""
from src.interpreter import Machine
from src.run_programs import load_words, load_data
from src.programs import prog_xor_demo, prog_copy_array


def _run(words, data=None, base=100) -> Machine:
    m = Machine()
    if data is not None:
        load_data(m, base, data)
    load_words(m, words)
    while m.step():
        pass
    return m


def test_xor() -> None:
    m = _run(prog_xor_demo())
    assert m.mem[2] == 5 ^ 3


def test_copy() -> None:
    m = _run(prog_copy_array(), [1, 2, 3, 4, 5])
    for i in range(5):
        assert m.mem[100 + i] == m.mem[200 + i]
