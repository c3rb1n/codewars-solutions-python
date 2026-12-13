def sum_array(arr: list[int]) -> int:
    if type(arr) != list or len(arr) < 2:
        return 0

    arr.sort()

    return sum(arr[1:-1])
