"""CLI для ассемблера и интерпретатора."""
import argparse

from src import assembler, interpreter


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog='uvm')
    sub = p.add_subparsers(dest='cmd', required=True)

    asm = sub.add_parser('assemble', help='собрать .asm → .bin')
    asm.add_argument('src')
    asm.add_argument('dst')
    asm.add_argument('--test', action='store_true')

    run = sub.add_parser('run', help='исполнить .bin')
    run.add_argument('bin')
    run.add_argument('dump')
    run.add_argument('lo', type=int)
    run.add_argument('hi', type=int)
    return p


def main() -> None:
    args = build_parser().parse_args()
    if args.cmd == 'assemble':
        assembler.assemble(args.src, args.dst, args.test)
    elif args.cmd == 'run':
        interpreter.run(args.bin, args.dump, args.lo, args.hi)


if __name__ == '__main__':
    main()
