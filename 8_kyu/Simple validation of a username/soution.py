import re


def validate_usr(username: str) -> bool:
    return bool(re.match(r"[a-z\d_]{4,16}$", username))
