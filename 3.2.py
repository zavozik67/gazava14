def fmt_fio(parts: list[str], capitalize: bool = True) -> str:
    """Собирает ФИО из списка частей в строку.

    Args:
        parts: Список строк (фамилия, имя, отчество).
        capitalize: Нужно ли приводить к формату Title Case.

    Returns:
        Отформатированное ФИО.
    """
    fio = " ".join(parts)
    if capitalize:
        return fio.title()
    return fio