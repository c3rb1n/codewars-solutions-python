from re import search


def is_loch_ness_monster(string: str) -> bool:
    return bool(search(r"3\.50|three fifty|tree fiddy", string))
