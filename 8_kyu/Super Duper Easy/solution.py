def problem(a: int | str) -> int | str:
    if type(a) == str:
        return "Error"

    return a * 50 + 6
