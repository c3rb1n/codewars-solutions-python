def remainder(a: int, b: int) -> int:
    if min(a, b) == 0:
        return None
    if max(a, b) == 0:
        return 0

    return max(a, b) % min(a, b)
