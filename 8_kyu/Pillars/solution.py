def pillars(num_pill: int, dist: int, width: int) -> int:
    return (
        0
        if num_pill < 2
        else (
            dist * 100
            if num_pill == 2
            else dist * (num_pill - 1) * 100 + width * (num_pill - 2)
        )
    )
