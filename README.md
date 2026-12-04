# UVM Assembler & Interpreter (Вариант №2)

Учебная виртуальная машина: 11-байтовые команды,
поля A/B/C/D, память данных и команд объединены.

## Язык ассемблера

Мнемоники (текстовый формат, в духе традиционных ассемблеров):

| Мнемоника | Аргументы | Поля |
|-----------|-----------|------|
| `load`    | addr, const | A=203, B=addr, C=const |
| `read`    | addr_src, addr_dst | A=226, B=addr_src, C=addr_dst |
| `write`   | addr_src, offset, addr_dst | A=59, B=addr_src, C=offset, D=addr_dst |
| `xor`     | addr_b, addr_c, addr_d | A=95, B=addr_b, C=addr_c, D=addr_d |

Формат строки: `мнемоника арг1, арг2, ...` (комментарии `;`).

## Функции

- `assembler.assemble(src_path, bin_path, test_mode)` — сборка.
- `assembler.parse_line(line)` — разбор одной строки в IR.
- `assembler.encode(cmd)` — IR → 11 байт.
- `interpreter.run(bin_path, dump_path, lo, hi)` — исполнение.
- `interpreter.dump_memory(lo, hi)` — XML-дамп.

## Сборка и тесты

```bash
make build        # сборка (проверка синтаксиса)
make test         # pytest
make run          # пример запуска
