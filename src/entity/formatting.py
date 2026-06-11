def format_output(grid: dict) -> dict:
    conversions = grid["conversions"]
    output_format = grid["format"]
    source_unit = grid["source_unit"]
    source_value = grid["source_value"]

    if output_format == "table":
        lines = []
        for target_unit, converted in conversions.items():
            rounded = round(converted, 1)
            lines.append(f"{source_value} {source_unit} = {rounded} {target_unit}")
        return {
            "status": "pass",
            "failed_lines": [],
            "output": "\n".join(lines),
        }

    return {
        "status": "fail",
        "failed_lines": [f"Unsupported format: {output_format}"],
    }
