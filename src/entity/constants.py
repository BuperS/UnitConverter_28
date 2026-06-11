"""도메인 상수 SSOT — PRD · FUNCTION_CONTRACT."""

METER_TO_FEET = 3.28084
METER_TO_YARD = 1.09361
DISPLAY_DECIMALS = 1

DEFAULT_REGISTRY: dict[str, float] = {
    "meter": 1.0,
    "feet": METER_TO_FEET,
    "yard": METER_TO_YARD,
}
