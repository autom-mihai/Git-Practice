def scale(raw: int, low: float, high: float) -> float:

    return low + raw / 27648 * (high - low)