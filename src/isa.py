"""Описание системы команд УВМ варианта №2."""

CMD_SIZE = 11
MEM_SIZE = 1 << 20

OP_LOAD = 203
OP_READ = 226
OP_WRITE = 59
OP_XOR = 95
OP_HALT = 0

DATA_BASE = 1000

"""
Позиции и маски полей (биты).
Поля разбиты согласно спецификации: A (8 бит), B, C, D.
"""
A_SHIFT, A_MASK = 0, 0xFF
B_SHIFT, B_MASK = 8, 0x3FFFFFF
C_SHIFT, C_MASK = 34, 0x3FFFFFF
D_SHIFT, D_MASK = 60, 0x3FFFFFF
