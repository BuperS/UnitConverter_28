import pytest

from entity.conversion import convert_length
from entity.registration import register_unit
from entity.validation import validate_input

DEFAULT_REGISTRY = {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}


def test_tc_3a_existing_units_unchanged_after_cubit_registration():
    # Arrange
    registry = dict(DEFAULT_REGISTRY)
    reg_grid = {"expr": "1 cubit = 0.4572 meter", "registry": registry}
    reg_result = register_unit(reg_grid)
    conv_grid = {
        "unit": "meter",
        "value": 1.0,
        "registry": reg_result["registry"],
    }

    # Act
    result = convert_length(conv_grid)

    # Assert
    assert reg_result["status"] == "pass"
    assert result["status"] == "pass"
    assert result["conversions"]["feet"] == pytest.approx(3.28084, abs=1e-5)
    assert result["conversions"]["yard"] == pytest.approx(1.09361, abs=1e-5)


def test_tc_3b_cubit_to_meter():
    # Arrange
    registry = dict(DEFAULT_REGISTRY)
    reg_grid = {"expr": "1 cubit = 0.4572 meter", "registry": registry}
    reg_result = register_unit(reg_grid)
    conv_grid = {
        "unit": "cubit",
        "value": 1.0,
        "registry": reg_result["registry"],
    }

    # Act
    result = convert_length(conv_grid)

    # Assert
    assert reg_result["status"] == "pass"
    assert result["status"] == "pass"
    assert result["conversions"]["meter"] == pytest.approx(0.4572, abs=1e-5)


def test_tc_3c_full_regression_after_unit_registration():
    # Arrange
    registry = dict(DEFAULT_REGISTRY)
    reg_grid = {"expr": "1 cubit = 0.4572 meter", "registry": registry}
    reg_result = register_unit(reg_grid)
    updated = reg_result["registry"]

    # Act & Assert — TC-1 회귀
    conv_a = convert_length({"unit": "meter", "value": 1.0, "registry": updated})
    assert conv_a["status"] == "pass"
    assert conv_a["conversions"]["feet"] == pytest.approx(3.28084, abs=1e-5)
    assert conv_a["conversions"]["yard"] == pytest.approx(1.09361, abs=1e-5)

    conv_b = convert_length(
        {"unit": "feet", "value": 3.28084, "registry": updated}
    )
    assert conv_b["status"] == "pass"
    assert conv_b["conversions"]["meter"] == pytest.approx(1.0, abs=1e-5)

    # Act & Assert — TC-2 회귀
    val_a = validate_input({"raw": "meter", "registry": updated})
    assert val_a["status"] == "fail"
    assert any("Invalid format" in line for line in val_a["failed_lines"])

    val_b = validate_input({"raw": "meter:abc", "registry": updated})
    assert val_b["status"] == "fail"
    assert any("Invalid number" in line for line in val_b["failed_lines"])

    val_c = validate_input({"raw": "meter:-1", "registry": updated})
    assert val_c["status"] == "fail"
    assert any("Negative" in line for line in val_c["failed_lines"])

    val_d = validate_input({"raw": "furlong:1", "registry": updated})
    assert val_d["status"] == "fail"
    assert any("Unknown unit" in line for line in val_d["failed_lines"])

    assert reg_result["status"] == "pass"
