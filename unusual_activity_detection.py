"""Flag unusual points in a short labeled series."""
from __future__ import annotations
import math

def flags(points: list[dict], z: float = 2.0) -> list[dict]:
    if len(points) < 3:
        raise ValueError("need at least three points")
    if z <= 0:
        raise ValueError("z must be positive")
    values = [float(point["value"]) for point in points]
    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    deviation = math.sqrt(variance)
    if deviation == 0:
        return []
    found = []
    for point, value in zip(points, values):
        score = abs(value - mean) / deviation
        if score >= z:
            found.append({"name": point["name"], "value": value, "score": score})
    return found

def main() -> None:
    print(flags([{"name": "mon", "value": 10}, {"name": "tue", "value": 10}, {"name": "wed", "value": 10}, {"name": "thu", "value": 100}])[0]["name"])

if __name__ == "__main__":
    main()
