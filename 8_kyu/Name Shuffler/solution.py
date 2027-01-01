def name_shuffler(str_: str) -> str:
    firstname, lastname = str_.split()

    return f"{lastname} {firstname}"
