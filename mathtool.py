import math
import sys


MAX_VALUE=10000      


HELP = """mathtool — решение уравнений вида A*x^2 + B*x + C = 0


Использование:
    python mathtool.py                         вывод справки
    python mathtool.py --help                  вывод справки
    python mathtool.py solve                   ввод коэффициентов с клавиатуры
    python mathtool.py solve -a 1 -b -3 -c 2   решение с заданными коэффициентами

Коэффициенты A, B, C — целые числа, по модулю не превышающие 10000."""


#Разбор параметров командной строки

args = sys.argv[1:]

if len(args) == 0 or args[0] == "--help":
    print(HELP)
    sys.exit(0)

if args[0] != "solve":
    print("ОШИБКА: неизвестная команда", file=sys.stderr)
    sys.exit(1)

#Получение и преобразование данных в целые числа
try:
    if len(args) == 1:
        a = int(input("Введите A: "))
        b = int(input("Введите B: "))
        c = int(input("Введите C: "))
    elif len(args) == 7 and args[1] == "-a" and args[3] == "-b" and args[5] == "-c":
        a = int(args[2])
        b = int(args[4])
        c = int(args[6])
    else:
        print("ОШИБКА: неверный набор параметров или неизвестный параметр", file=sys.stderr)
        sys.exit(1)
except ValueError:
    print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
    sys.exit(1)

#Проверка диапазона
if abs(a) > MAX_VALUE or abs(b) > MAX_VALUE or abs(c) > MAX_VALUE:
    print("ОШИБКА: значение вне допустимого диапазона", file=sys.stderr)
    sys.exit(1)

# решение уравнения и рузультат
if a == 0 and b == 0:
    # Неизвестного нет: это не уравнение
    print("ОШИБКА: это не уравнение, неизвестное отсутствует", file=sys.stderr)
    sys.exit(1)
elif a == 0:
    # Линейное уравнение B*x + C = 0
    print("Уравнение линейное")
    x = -c / b
    print(f"x = {x:.3f}")
else:
    # Квадратное уравнение
    print("Уравнение квадратное")
    d = b * b - 4 * a * c
    print(f"D = {d}")
# Знак дискриминанта проверяем до math.sqrt
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print(f"x1 = {x1:.3f}")
        print(f"x2 = {x2:.3f}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"x = {x:.3f}")
    else:
        print("Действительных корней нет")