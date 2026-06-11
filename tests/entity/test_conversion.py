import pytest

from entity.conversion import convert_length
from entity.formatting import format_output
from tests._approval import assert_matches_golden, format_conversions

DEFAULT_REGISTRY = {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}

GOLDEN_TC_1A = "tc_1a_meter_1_conversions.approved.txt"
GOLDEN_TC_1D = "tc_1d_meter_2_5_table.approved.txt"


def test_tc_1a_meter_to_feet_yard():
    # Arrange
    grid = {"unit": "meter", "value": 1.0, "registry": DEFAULT_REGISTRY}

    # Act
    result = convert_length(grid)

    # Assert — Golden Master (내부값, SSOT ±1e-5)
    assert result["status"] == "pass"
    conv = result["conversions"]
    assert conv["feet"] == pytest.approx(3.28084, abs=1e-5)
    assert conv["yard"] == pytest.approx(1.09361, abs=1e-5)
    assert_matches_golden(format_conversions(conv), GOLDEN_TC_1A)


def test_tc_1b_feet_to_meter():
    # Arrange
    grid = {"unit": "feet", "value": 3.28084, "registry": DEFAULT_REGISTRY}

    # Act
    result = convert_length(grid)

    # Assert — Golden Master (역환산 meter ≈ 1.0)
    assert result["status"] == "pass"
    assert result["conversions"]["meter"] == pytest.approx(1.0, abs=1e-5)


def test_tc_1c_same_input_produces_identical_results():
    # Arrange
    grid = {"unit": "meter", "value": 1.0, "registry": DEFAULT_REGISTRY}

    # Act
    result_first = convert_length(grid)
    result_second = convert_length(grid)

    # Assert — Golden Master (재현성)
    assert result_first["status"] == "pass"
    assert result_second["status"] == "pass"
    assert result_first["conversions"] == result_second["conversions"]


def test_tc_1d_table_format_one_decimal_place():
    # Arrange
    conv_grid = {"unit": "meter", "value": 2.5, "registry": DEFAULT_REGISTRY}
    conv_result = convert_length(conv_grid)
    format_grid = {
        "conversions": conv_result["conversions"],
        "format": "table",
        "source_unit": "meter",
        "source_value": 2.5,
    }

    # Act
    result = format_output(format_grid)

    # Assert — Golden Master (table 전체 출력, FUNCTION_CONTRACT · README)
    assert conv_result["status"] == "pass"
    assert result["status"] == "pass"
    assert_matches_golden(result["output"], GOLDEN_TC_1D)
