def update_light(current: str) -> str:
    lights = ["green", "yellow", "red", "green"]

    return lights[lights.index(current) + 1]
