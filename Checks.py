def check_limits(readings: dict[str, float], limits: dict[str, tuple[float, float]]) -> list[str]:
    violations = []
    for sensor, value in readings.items():
        if sensor in limits:
            low, high = limits[sensor]
            if value < low or value > high:
                violations.append(sensor)
    return violations