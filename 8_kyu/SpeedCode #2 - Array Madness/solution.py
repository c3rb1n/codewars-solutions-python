def array_madness(a: list[int], b: list[int]) -> bool:
    a_sum = 0
    b_sum = 0

    for i in range(len(a)):
        a_sum += a[i] ** 2

    for i in range(len(b)):
        b_sum += b[i] ** 3

    return a_sum > b_sum
