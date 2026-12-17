def filter_scores(
    data_dict: dict[str, int | float], min_value: int | float
) -> dict[str, int | float]:
    """Оставляет в словаре только оценки не ниже порога.

    Args:
        data_dict: Словарь предмет -> оценка.
        min_value: Минимально допустимое значение.

    Returns:
        Новый словарь с подходящими оценками.
    """
    result = {}
    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value
    return result