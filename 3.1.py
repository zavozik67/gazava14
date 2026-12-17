def calc_avg(numbers: list[int | float]) -> float:
    """Считает среднее арифметическое списка чисел.

    Args:
        numbers: Список чисел.

    Returns:
        Среднее значение или 0.0, если список пуст.
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
