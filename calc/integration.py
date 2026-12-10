import math


MAX_STEPS = 100_000


def ratio(x):
    """Вычисляет x / (x + 1)."""
    return x / (x + 1)


def root(x):
    """Вычисляет корень из x² + 1."""
    return math.sqrt(x * x + 1)


FUNCTIONS = {
    "ratio": (ratio, "F(x) = x / (x + 1)", 0, 20, True),
    "root": (root, "F(x) = sqrt(x^2 + 1)", -5, 5, False),
}


def validate_bounds(start, end, lower, upper, inclusive):
    """Проверяет конечность, порядок и попадание пределов в промежуток."""
    if not math.isfinite(start) or not math.isfinite(end):
        raise ValueError("пределы интегрирования должны быть конечными числами")
    if start >= end:
        raise ValueError("начальный предел не меньше конечного")

    if inclusive:
        allowed = lower <= start < end <= upper
    else:
        allowed = lower < start < end < upper
    if not allowed:
        raise ValueError("предел вне промежутка функции")


def integrate(function, start, end, steps):
    """Складывает площади прямоугольников по левым концам отрезков."""
    if not 1 <= steps <= MAX_STEPS:
        raise ValueError(f"количество шагов вне диапазона 1..{MAX_STEPS}")

    dx = (end - start) / steps
    total = 0.0
    for i in range(steps):
        x = start + i * dx
        total += function(x) * dx
    return total
