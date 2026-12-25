def how_much_i_love_you(nb_petals: int) -> str:
    return [
        "not at all",
        "I love you",
        "a little",
        "a lot",
        "passionately",
        "madly",
        "not at all",
    ][nb_petals % 6]
