def convert_length(grid: dict) -> dict:
    unit = grid["unit"]
    value = grid["value"]
    registry = grid["registry"]

    meters = value / registry[unit]
    conversions = {
        target_unit: meters * ratio for target_unit, ratio in registry.items()
    }

    return {
        "status": "pass",
        "failed_lines": [],
        "conversions": conversions,
    }
