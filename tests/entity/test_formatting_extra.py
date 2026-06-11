import json

from entity.constants import DEFAULT_REGISTRY
from entity.conversion import convert_length
from entity.formatting import format_output


def _format_grid(output_format: str) -> dict:
    conv_result = convert_length(
        {"unit": "meter", "value": 2.5, "registry": DEFAULT_REGISTRY}
    )
    return {
        "conversions": conv_result["conversions"],
        "format": output_format,
        "source_unit": "meter",
        "source_value": 2.5,
    }, conv_result


def test_format_json_output_rounded_conversions():
    # Arrange
    format_grid, conv_result = _format_grid("json")

    # Act
    result = format_output(format_grid)

    # Assert
    assert conv_result["status"] == "pass"
    assert result["status"] == "pass"
    parsed = json.loads(result["output"])
    assert parsed["source_unit"] == "meter"
    assert parsed["source_value"] == 2.5
    assert parsed["conversions"]["feet"] == 8.2
    assert parsed["conversions"]["yard"] == 2.7


def test_format_csv_output_rounded_conversions():
    # Arrange
    format_grid, conv_result = _format_grid("csv")

    # Act
    result = format_output(format_grid)

    # Assert
    assert conv_result["status"] == "pass"
    assert result["status"] == "pass"
    lines = result["output"].strip().splitlines()
    assert lines[0] == "source_unit,source_value,target_unit,converted_value"
    assert "meter,2.5,meter,2.5" in lines
    assert "meter,2.5,feet,8.2" in lines
    assert "meter,2.5,yard,2.7" in lines
