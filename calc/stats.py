import math


MAX_COUNT = 20
MAX_VALUE = 10_000


def mean(values):
    """Вычисляет среднее арифметическое."""
    return sum(values) / len(values)


def sum_squares(values):
    """Складывает квадраты чисел."""
    return sum(value * value for value in values)


def mean_square_root(values):
    """Вычисляет корень из среднего квадратов."""
    return math.sqrt(sum_squares(values) / len(values))


def squared_deviations(values):
    """Складывает квадраты отклонений от среднего."""
    average = mean(values)
    return sum((value - average) ** 2 for value in values)


def variance(values):
    """Делит сумму квадратов отклонений на количество чисел."""
    return squared_deviations(values) / len(values)


def rms_deviation(values):
    """Вычисляет корень из дисперсии."""
    return math.sqrt(variance(values))


def sample_deviation(values):
    """Считает отклонение с делением на N − 1 или возвращает None."""
    if len(values) == 1:
        return None
    return math.sqrt(squared_deviations(values) / (len(values) - 1))


def positive_count(values):
    """Считает числа строго больше нуля."""
    return sum(value > 0 for value in values)


def negative_count(values):
    """Считает числа строго меньше нуля."""
    return sum(value < 0 for value in values)


INDICATORS = (
    ("Количество", len, "d"),
    ("Сумма", sum, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_squares, ".3f"),
    ("Ср. кв.", mean_square_root, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", rms_deviation, ".3f"),
    ("Станд. откл.", sample_deviation, ".3f"),
    ("Наименьшее", min, ".3f"),
    ("Наибольшее", max, ".3f"),
    ("Положительных", positive_count, "d"),
    ("Отрицательных", negative_count, "d"),
)
