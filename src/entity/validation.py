def validate_input(grid: dict) -> dict:
    raw = grid["raw"]
    registry = grid["registry"]

    if ":" not in raw:
        return {
            "status": "fail",
            "failed_lines": ["Invalid format. Use unit:value (ex: meter:2.5)"],
        }

    unit, _, value_str = raw.partition(":")
    unit = unit.strip()
    value_str = value_str.strip()

    try:
        value = float(value_str)
    except ValueError:
        return {
            "status": "fail",
            "failed_lines": [f"Invalid number: {value_str}"],
        }

    if value < 0:
        return {
            "status": "fail",
            "failed_lines": [f"Negative value not allowed: {value}"],
        }

    if unit not in registry:
        return {
            "status": "fail",
            "failed_lines": [f"Unknown unit: {unit}"],
        }

    return {
        "status": "pass",
        "failed_lines": [],
        "unit": unit,
        "value": value,
    }
