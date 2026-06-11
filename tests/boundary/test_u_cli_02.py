from argparse import Namespace

from entity.config import DEFAULT_REGISTRY
from boundary.cli import build_registry, run_conversion


def test_u_cli_02_invalid_format_returns_fail():
    # Given: ':' 없는 입력
    # When: run_conversion
    # Then: fail — entity 검증 결과 전달 (변환 없음)
    result = run_conversion("meter", DEFAULT_REGISTRY, "table")

    assert result["status"] == "fail"
    assert result["failed_lines"]
    assert any("Invalid format" in line for line in result["failed_lines"])


def test_u_reg_01_build_registry_skips_empty_registration():
    # Given: 등록 프롬프트 빈 문자열
    # When: build_registry
    # Then: 기본 registry 유지
    args = Namespace(config=None)
    registry = build_registry(args, register_expr="")

    assert registry == DEFAULT_REGISTRY
