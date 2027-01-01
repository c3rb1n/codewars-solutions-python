def battery_bars(percent: int) -> str:
    return f"[{"#" * (percent // 20) + "." * (5 - percent // 20)}]"
