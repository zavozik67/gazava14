def sum_numbers(*args: int | float) -> int | float:
    """Возвращает сумму произвольного количества чисел.

    Args:
        *args: Числовые аргументы для суммирования.

    Returns:
        Сумма всех переданных чисел.
    """
    return sum(args)


print(sum_numbers(1, 2, 3, 4, 5))