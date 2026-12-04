"""Интерпретатор УВМ: память, цикл, АЛУ."""
from src.isa import (
    CMD_SIZE, MEM_SIZE, OP_LOAD, OP_READ, OP_WRITE, OP_XOR,
    A_SHIFT, B_SHIFT, C_SHIFT, D_SHIFT,
    A_MASK, B_MASK, C_MASK, D_MASK,
)


class Machine:
    """Модель УВМ с объединённой памятью."""

    def __init__(self) -> None:
        self.mem = [0] * MEM_SIZE
        self.pc = 0

    def load_program(self, path: str) -> None:
        with open(path, 'rb') as f:
            data = f.read()
        for i in range(0, len(data), CMD_SIZE):
            chunk = data[i:i + CMD_SIZE]
            word = int.from_bytes(chunk, 'little')
            self.mem[self.pc] = word
            self.pc += CMD_SIZE

    def step(self) -> bool:
        """Выполнить одну команду. Вернуть False в конце программы."""
        if self.pc >= MEM_SIZE:
            return False
        word = self.mem[self.pc]
        ir = self._decode(word)
        self._execute(ir)
        return True

    @staticmethod
    def _decode(word: int) -> dict:
        return {
            'A': (word >> A_SHIFT) & A_MASK,
            'B': (word >> B_SHIFT) & B_MASK,
            'C': (word >> C_SHIFT) & C_MASK,
            'D': (word >> D_SHIFT) & D_MASK,
        }

    def _execute(self, ir: dict) -> None:
        op = ir['A']
        if op == OP_LOAD:
            self.mem[ir['B']] = ir['C']
            self.pc += CMD_SIZE
        elif op == OP_READ:
            self.mem[ir['C']] = self.mem[self.mem[ir['B']]]
            self.pc += CMD_SIZE
        elif op == OP_WRITE:
            src = self.mem[ir['B']]
            addr = self.mem[ir['D']] + ir['C']
            self.mem[addr] = src
            self.pc += CMD_SIZE
        elif op == OP_XOR:
            lhs = self.mem[self.mem[ir['C']]]
            rhs = self.mem[ir['B']]
            self.mem[ir['D']] = lhs ^ rhs
            self.pc += CMD_SIZE
        else:
            raise ValueError(f'bad opcode {op}')

    def dump_xml(self, lo: int, hi: int, path: str) -> None:
        """Сохранить дамп памяти [lo, hi) в XML."""
        lines = ['<memory>']
        for addr in range(lo, hi):
            lines.append(f'  <cell addr="{addr}" '
                         f'value="{self.mem[addr]}"/>')
        lines.append('</memory>')
        with open(path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))


def run(bin_path: str, dump_path: str,
        lo: int, hi: int) -> None:
    """Запустить программу и сохранить дамп."""
    m = Machine()
    m.load_program(bin_path)
    while m.step():
        pass
    m.dump_xml(lo, hi, dump_path)
