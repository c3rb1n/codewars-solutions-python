def sum_of_differences(arr: list[int]) -> int:
    sorted_arr = sorted(arr, reverse=True)
    result = 0

    for i in range(len(sorted_arr)):
        if i + 1 == len(sorted_arr):
            break
        else:
            result += sorted_arr[i] - sorted_arr[i + 1]

    return result
