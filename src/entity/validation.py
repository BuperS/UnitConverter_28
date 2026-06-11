def _fail(*lines: str) -> dict:
    return {"status": "fail", "failed_lines": list(lines)}


def validate_input(grid: dict) -> dict:
    raw = grid["raw"]
    registry = grid["registry"]

    if ":" not in raw:
        return _fail("Invalid format. Use unit:value (ex: meter:2.5)")

    unit, _, value_str = raw.partition(":")
    unit = unit.strip()
    value_str = value_str.strip()

    try:
        value = float(value_str)
    except ValueError:
        return _fail(f"Invalid number: {value_str}")

    if value < 0:
        return _fail(f"Negative value not allowed: {value}")

    if unit not in registry:
        return _fail(f"Unknown unit: {unit}")

    return {
        "status": "pass",
        "failed_lines": [],
        "unit": unit,
        "value": value,
    }
