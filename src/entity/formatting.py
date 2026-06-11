import csv
import io
import json

from entity.constants import DISPLAY_DECIMALS


def _rounded_conversions(conversions: dict[str, float]) -> dict[str, float]:
    return {
        unit: round(value, DISPLAY_DECIMALS) for unit, value in conversions.items()
    }


def format_output(grid: dict) -> dict:
    conversions = grid["conversions"]
    output_format = grid["format"]
    source_unit = grid["source_unit"]
    source_value = grid["source_value"]
    rounded = _rounded_conversions(conversions)

    if output_format == "table":
        lines = []
        for target_unit, converted in rounded.items():
            lines.append(f"{source_value} {source_unit} = {converted} {target_unit}")
        return {
            "status": "pass",
            "failed_lines": [],
            "output": "\n".join(lines),
        }

    if output_format == "json":
        payload = {
            "source_unit": source_unit,
            "source_value": source_value,
            "conversions": rounded,
        }
        return {
            "status": "pass",
            "failed_lines": [],
            "output": json.dumps(payload),
        }

    if output_format == "csv":
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow(
            ["source_unit", "source_value", "target_unit", "converted_value"]
        )
        for target_unit, converted in rounded.items():
            writer.writerow([source_unit, source_value, target_unit, converted])
        return {
            "status": "pass",
            "failed_lines": [],
            "output": buffer.getvalue().strip(),
        }

    return {
        "status": "fail",
        "failed_lines": [f"Unsupported format: {output_format}"],
    }
