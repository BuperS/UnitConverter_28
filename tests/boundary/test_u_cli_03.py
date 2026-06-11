import json

from entity.constants import DEFAULT_REGISTRY
from boundary.cli import run_conversion


def test_u_cli_03_json_format_output():
    # Given: meter:2.5 + json format
    # When: run_conversion
    # Then: pass + JSON with rounded conversions
    result = run_conversion("meter:2.5", DEFAULT_REGISTRY, "json")

    assert result["status"] == "pass"
    parsed = json.loads(result["output"])
    assert parsed["conversions"]["feet"] == 8.2
    assert parsed["conversions"]["yard"] == 2.7
