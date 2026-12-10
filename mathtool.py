import sys

from calc import equation
from cli import build_parser, normalize_float_options


def handle_solve(args):
    """Получает коэффициенты и печатает решение в формате первой работы."""
    a, b, c = args.a, args.b, args.c
    if a is None and b is None and c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом") from None
        except EOFError:
            raise ValueError("введены не все коэффициенты") from None
    elif a is None or b is None or c is None:
        raise ValueError("укажите все три коэффициента либо ни одного")

    # Расчёт вынесен в модуль, а формат вывода остался здесь.
    d, roots = equation.solve(a, b, c)
    if d is None:
        print("Уравнение линейное")
    else:
        print("Уравнение квадратное")
        print(f"D = {d}")

    if not roots:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    return 0


HANDLERS = {
    "solve": handle_solve,
}


def main(argv):
    """Разбирает параметры и возвращает код выполнения команды."""
    parser = build_parser()
    args = parser.parse_args(normalize_float_options(argv))
    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (OSError, ValueError) as error:
        # Ошибки данных отделены от вывода результата.
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
