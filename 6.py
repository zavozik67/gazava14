def find_common_elements(
    list1: list[int | str], list2: list[int | str]
) -> list[int | str]:
    """Возвращает список общих элементов двух списков без дубликатов.

    Args:
        list1: Первый список.
        list2: Второй список.

    Returns:
        Список уникальных элементов, которые есть в обоих списках.
    """
    return list(set(list1) & set(list2))


list1 = [1, 2, 3, 4, 5, 5]
list2 = [4, 5, 6, 7, 8, 5]
common = find_common_elements(list1, list2)
print(common)