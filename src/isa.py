"""Описание ISA УВМ варианта №2."""

CMD_SIZE = 11

OP_LOAD = 203
OP_READ = 226
OP_WRITE = 59
OP_XOR = 95

# Позиции и маски полей (биты)
A_SHIFT, A_MASK = 0, 0xFF
B_SHIFT, B_MASK = 8, 0x3FFFFFF
C_SHIFT, C_MASK = 34, 0x3FFFFFF
D_SHIFT, D_MASK = 60, 0x3FFFFFF

MEM_SIZE = 1 << 26  # 64 MiB для адресов до 26 бит
