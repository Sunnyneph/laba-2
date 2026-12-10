import argparse

from calc import equation, stats


def build_parser():
    """Готовит параметры и справку для всех команд."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Решение уравнений и обработка числовых рядов.",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command")

    solve = commands.add_parser(
        "solve", help="решение уравнения A*x^2 + B*x + C = 0", allow_abbrev=False
    )
    for name in ("a", "b", "c"):
        solve.add_argument(
            f"-{name}",
            type=int,
            help=f"целый коэффициент {name.upper()}, модуль до {equation.MAX_VALUE}",
        )

    stats_cmd = commands.add_parser(
        "stats", help="показатели числовой последовательности", allow_abbrev=False
    )
    stats_cmd.add_argument(
        "--input", help=f"файл с числами (до {stats.MAX_COUNT}); без файла читается stdin"
    )

    return parser


def normalize_float_options(argv):
    """Передаёт argparse отрицательные числа вида -1e-3 как часть параметра."""
    arguments = []
    words = iter(argv)
    for word in words:
        if word == "--":
            arguments.append(word)
            arguments.extend(words)
            break
        if word in ("--eps", "--from", "--to"):
            value = next(words, None)
            if value is not None:
                try:
                    float(value)
                except ValueError:
                    arguments.extend((word, value))
                else:
                    arguments.append(f"{word}={value}")
                continue
        arguments.append(word)
    return arguments
