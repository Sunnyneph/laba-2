import math


MAX_VALUE = 10_000


def solve(a, b, c):
    """Возвращает дискриминант и корни. Для линейного уравнения D равно None."""
    if abs(a) > MAX_VALUE or abs(b) > MAX_VALUE or abs(c) > MAX_VALUE:
        raise ValueError("значение вне допустимого диапазона")

    if a == 0 and b == 0:
        raise ValueError("это не уравнение, неизвестное отсутствует")
    if a == 0:
        x = -c / b
        return None, (x,)

    d = b * b - 4 * a * c
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        return d, (x1, x2)
    if d == 0:
        x = -b / (2 * a)
        return d, (x,)
    return d, ()
