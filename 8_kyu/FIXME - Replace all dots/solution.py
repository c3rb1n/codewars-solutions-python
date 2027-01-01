import re


def replace_dots(s: str) -> str:
    return re.sub(r"\.", "-", s)
