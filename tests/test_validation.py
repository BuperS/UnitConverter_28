from validation import validate_input

DEFAULT_REGISTRY = {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}


def test_tc_2a_missing_colon_rejected():
    # Arrange
    grid = {"raw": "meter", "registry": DEFAULT_REGISTRY}

    # Act
    result = validate_input(grid)

    # Assert
    assert result["status"] == "fail"
    assert result["failed_lines"], "fail 시 failed_lines는 비어 있으면 안 됨"
    assert any(
        "Invalid format" in line for line in result["failed_lines"]
    )
