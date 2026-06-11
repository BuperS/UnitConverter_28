from entity.config import DEFAULT_REGISTRY
from boundary.cli import run_conversion
from tests._approval import assert_matches_golden

GOLDEN_TC_1D = "tc_1d_meter_2_5_table.approved.txt"


def test_u_cli_01_valid_input_returns_table_output():
    # Given: meter:2.5 + 기본 registry
    # When: run_conversion (Track A 파이프라인)
    # Then: pass + table golden 출력
    result = run_conversion("meter:2.5", DEFAULT_REGISTRY, "table")

    assert result["status"] == "pass"
    assert result["failed_lines"] == []
    assert_matches_golden(result["output"], GOLDEN_TC_1D)
