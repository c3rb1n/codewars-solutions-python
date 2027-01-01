def divisible_by(numbers: list[int], divisor: int) -> list[int]:
    result = []

    for num in numbers:
        if num % divisor == 0:
            result.append(num)

    return result
