def get_status(is_busy: bool) -> dict[str, str]:
    status = "busy" if is_busy else "available"

    return {"status": status}
