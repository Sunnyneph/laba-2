import math


MAX_TERMS = 10_000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100_000
DIGITS = math.ceil(-math.log10(MAX_EPS))


def sign(n):
    """Возвращает плюс для нечётного номера и минус для чётного."""
    return 1 if n % 2 else -1


def sqplus(n):
    """Вычисляет n-е слагаемое ряда sqplus."""
    return sign(n) / (n * n + 1)


def third(n):
    """Вычисляет n-е слагаемое ряда third."""
    return sign(n) / (3 * n)


SERIES = {
    "third": (third, "S = 1/3 - 1/6 + 1/9 - 1/12 + ..."),
    "sqplus": (sqplus, "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."),
}


def sum_by_terms(term, count):
    """Возвращает сумму первых count слагаемых и их количество."""
    if not 1 <= count <= MAX_TERMS:
        raise ValueError(f"количество слагаемых вне диапазона 1..{MAX_TERMS}")

    total = 0.0
    for n in range(1, count + 1):
        total += term(n)
    return total, count


def sum_by_eps(term, eps):
    """Возвращает сумму и число слагаемых до достижения точности."""
    if not math.isfinite(eps) or not 0 < eps <= MAX_EPS:
        raise ValueError(f"точность вне диапазона 0 < eps <= {MAX_EPS}")

    total = 0.0
    for n in range(1, MAX_ITERATIONS + 1):
        value = term(n)
        total += value
        if abs(value) < eps:
            return total, n
    raise ValueError("точность не достигнута")
