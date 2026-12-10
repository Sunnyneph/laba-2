import math
import sys


MAX_VALUE = 10000

HELP = """mathtool — решение уравнений вида A*x^2 + B*x + C = 0


Использование:
    python mathtool.py                         вывод справки
    python mathtool.py --help                  вывод справки
    python mathtool.py solve                   ввод коэффициентов с клавиатуры
    python mathtool.py solve -a 1 -b -3 -c 2   решение с заданными коэффициентами

Коэффициенты A, B, C — целые числа, по модулю не превышающие 10000."""


# В sys.argv первым идёт имя файла программы. Срез [1:] пропускает его.
args = sys.argv[1:]

# Если список пуст, Python не проверяет вторую часть условия после or.
# Поэтому в этом случае обращения к args[0] не будет.
if len(args) == 0 or args[0] == "--help":
    print(HELP)
    sys.exit(0)

# Код 1 означает ошибку. Сообщение печатается в отдельный поток stderr.
if args[0] != "solve":
    print("ОШИБКА: неизвестная команда", file=sys.stderr)
    sys.exit(1)

# input() и аргументы командной строки дают строки. int() переводит их в целые числа.
try:
    if len(args) == 1:
        # После имени файла написали только solve, поэтому спрашиваем коэффициенты.
        a = int(input("Введите A: "))
        b = int(input("Введите B: "))
        c = int(input("Введите C: "))
    elif len(args) == 7 and args[1] == "-a" and args[3] == "-b" and args[5] == "-c":
        # В списке семь строк: solve и по две строки на каждый коэффициент.
        a = int(args[2])
        b = int(args[4])
        c = int(args[6])
    else:
        print("ОШИБКА: неверный набор параметров или неизвестный параметр", file=sys.stderr)
        sys.exit(1)
except ValueError:
    # int() вызывает ValueError, если ему передали, например, "abc" или "2.5".
    print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
    sys.exit(1)

# abs() позволяет одной проверкой ограничить и отрицательные, и положительные числа.
if abs(a) > MAX_VALUE or abs(b) > MAX_VALUE or abs(c) > MAX_VALUE:
    print("ОШИБКА: значение вне допустимого диапазона", file=sys.stderr)
    sys.exit(1)

if a == 0 and b == 0:
    # При A = B = 0 из записи исчезает x. По условию это ошибка при любом C.
    print("ОШИБКА: это не уравнение, неизвестное отсутствует", file=sys.stderr)
    sys.exit(1)
elif a == 0:
    # Осталось B*x + C = 0. Здесь B уже точно отлично от нуля.
    print("Уравнение линейное")
    x = -c / b
    print(f"x = {x:.3f}")  # .3f выводит три знака после десятичной точки.
else:
    print("Уравнение квадратное")
    d = b * b - 4 * a * c
    print(f"D = {d}")

    # По знаку D определяем число действительных корней.
    # math.sqrt() вызывается только при положительном D.
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print(f"x1 = {x1:.3f}")
        print(f"x2 = {x2:.3f}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"x = {x:.3f}")
    else:
        # Отсутствие действительных корней считается успешным результатом.
        print("Действительных корней нет")
