from entity.constants import DEFAULT_REGISTRY
from entity.registration import register_unit


def test_register_unit_invalid_expr_rejected():
    # Arrange
    grid = {"expr": "not a valid registration", "registry": dict(DEFAULT_REGISTRY)}

    # Act
    result = register_unit(grid)

    # Assert
    assert result["status"] == "fail"
    assert result["failed_lines"]
    assert any(
        "Invalid registration" in line for line in result["failed_lines"]
    )
