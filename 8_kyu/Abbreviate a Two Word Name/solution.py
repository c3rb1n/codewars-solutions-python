def abbrev_name(name: str) -> str:
    name1, name2 = name.upper().split()

    return f"{name1[0]}.{name2[0]}"
