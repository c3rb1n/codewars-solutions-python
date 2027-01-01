def flick_switch(lst: list[str]) -> list[bool]:
    is_flick = False
    result = []

    for item in lst:
        if item == "flick":
            is_flick = not is_flick

        result.append(not is_flick)

    return result
