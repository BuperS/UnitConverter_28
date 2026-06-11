"""CLI 파이프라인 — F1 → F2 → F5 오케스트레이션 (Track A)."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable

from entity.config import DEFAULT_REGISTRY, load_config
from entity.conversion import convert_length
from entity.formatting import format_output
from entity.registration import register_unit
from entity.validation import validate_input


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Unit length converter")
    parser.add_argument("--config", help="JSON or YAML config path")
    parser.add_argument(
        "--format",
        default="table",
        choices=["table", "json", "csv"],
        help="Output format (default: table)",
    )
    return parser.parse_args(argv)


def build_registry(
    args: argparse.Namespace,
    *,
    register_expr: str | None = None,
    prompt: Callable[[str], str] = input,
) -> dict:
    registry = dict(DEFAULT_REGISTRY)

    if args.config:
        config_result = load_config({"path": args.config, "registry": registry})
        if config_result["status"] == "fail":
            print(config_result["failed_lines"][0])
            sys.exit(1)
        registry = config_result["registry"]

    if register_expr is None:
        register_expr = prompt("Register unit (Enter to skip): ").strip()

    if register_expr:
        register_result = register_unit({"expr": register_expr, "registry": registry})
        if register_result["status"] == "fail":
            print(register_result["failed_lines"][0])
            sys.exit(1)
        registry = register_result["registry"]

    return registry


def run_conversion(raw: str, registry: dict, output_format: str) -> dict:
    validated = validate_input({"raw": raw, "registry": registry})
    if validated["status"] == "fail":
        return validated

    converted = convert_length(
        {
            "unit": validated["unit"],
            "value": validated["value"],
            "registry": registry,
        }
    )
    if converted["status"] == "fail":
        return converted

    formatted = format_output(
        {
            "conversions": converted["conversions"],
            "format": output_format,
            "source_unit": validated["unit"],
            "source_value": validated["value"],
        }
    )
    if formatted["status"] == "fail":
        return formatted

    return {
        "status": "pass",
        "failed_lines": [],
        "output": formatted["output"],
    }


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    registry = build_registry(args)
    raw = input("Insert value for converting (ex: meter:2.5): ")
    result = run_conversion(raw, registry, args.format)
    if result["status"] == "fail":
        print(result["failed_lines"][0])
        return
    print(result["output"])
