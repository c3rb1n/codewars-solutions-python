def set_alarm(employed: bool, vacation: bool) -> bool:
    return False if vacation else True if employed else False
