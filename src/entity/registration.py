import re

REGISTER_UNIT_PATTERN = re.compile(
    r"1\s+(\w+)\s*=\s*([\d.]+)\s+meter",
    re.IGNORECASE,
)


def register_unit(grid: dict) -> dict:
    expr = grid["expr"].strip()
    registry = dict(grid["registry"])

    match = REGISTER_UNIT_PATTERN.match(expr)
    if not match:
        return {
            "status": "fail",
            "failed_lines": ["Invalid registration expression"],
        }

    unit_name = match.group(1)
    meters_per_unit = float(match.group(2))
    registry[unit_name] = 1.0 / meters_per_unit

    return {
        "status": "pass",
        "failed_lines": [],
        "registry": registry,
    }
