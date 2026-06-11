import json

import pytest

from entity.config import DEFAULT_REGISTRY, load_config


def test_load_config_json_merges_registry(tmp_path):
    # Arrange
    config_file = tmp_path / "units.json"
    config_file.write_text(json.dumps({"feet": 3.5}), encoding="utf-8")
    grid = {"path": str(config_file), "registry": dict(DEFAULT_REGISTRY)}

    # Act
    result = load_config(grid)

    # Assert
    assert result["status"] == "pass"
    assert result["failed_lines"] == []
    assert result["registry"]["meter"] == 1.0
    assert result["registry"]["feet"] == 3.5
    assert result["registry"]["yard"] == DEFAULT_REGISTRY["yard"]


def test_load_config_yaml_merges_registry(tmp_path):
    # Arrange
    config_file = tmp_path / "units.yaml"
    config_file.write_text("feet: 3.5\n", encoding="utf-8")
    grid = {"path": str(config_file), "registry": dict(DEFAULT_REGISTRY)}

    # Act
    result = load_config(grid)

    # Assert
    assert result["status"] == "pass"
    assert result["registry"]["feet"] == 3.5


def test_load_config_file_not_found():
    # Arrange
    grid = {"path": "missing-config.json", "registry": dict(DEFAULT_REGISTRY)}

    # Act
    result = load_config(grid)

    # Assert
    assert result["status"] == "fail"
    assert result["failed_lines"]
    assert any("not found" in line.lower() for line in result["failed_lines"])


def test_load_config_invalid_json(tmp_path):
    # Arrange
    config_file = tmp_path / "bad.json"
    config_file.write_text("{not json", encoding="utf-8")
    grid = {"path": str(config_file), "registry": dict(DEFAULT_REGISTRY)}

    # Act
    result = load_config(grid)

    # Assert
    assert result["status"] == "fail"
    assert result["failed_lines"]
    assert any("parse" in line.lower() for line in result["failed_lines"])
