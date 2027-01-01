def square_or_square_root(arr: list[int]) -> list[int]:
    return [n**0.5 if int(n**0.5) == n**0.5 else n**2 for n in arr]
