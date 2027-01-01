from datetime import datetime


def is_today(date: datetime) -> bool:
    return datetime.date(datetime.today()) == datetime.date(date)
