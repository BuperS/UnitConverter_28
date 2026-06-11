import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from config import DEFAULT_REGISTRY, load_config
from conversion import convert_length
from formatting import format_output
from registration import register_unit
from validation import validate_input


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Unit length converter")
    parser.add_argument("--config", help="JSON or YAML config path")
    parser.add_argument(
        "--format",
        default="table",
        choices=["table", "json", "csv"],
        help="Output format (default: table)",
    )
    return parser.parse_args()


def build_registry(args: argparse.Namespace) -> dict:
    registry = dict(DEFAULT_REGISTRY)

    if args.config:
        config_result = load_config({"path": args.config, "registry": registry})
        if config_result["status"] == "fail":
            print(config_result["failed_lines"][0])
            sys.exit(1)
        registry = config_result["registry"]

    register_expr = input("Register unit (Enter to skip): ").strip()
    if register_expr:
        register_result = register_unit({"expr": register_expr, "registry": registry})
        if register_result["status"] == "fail":
            print(register_result["failed_lines"][0])
            sys.exit(1)
        registry = register_result["registry"]

    return registry


def run_conversion(raw: str, registry: dict, output_format: str) -> None:
    validated = validate_input({"raw": raw, "registry": registry})
    if validated["status"] == "fail":
        print(validated["failed_lines"][0])
        return

    converted = convert_length(
        {
            "unit": validated["unit"],
            "value": validated["value"],
            "registry": registry,
        }
    )

    formatted = format_output(
        {
            "conversions": converted["conversions"],
            "format": output_format,
            "source_unit": validated["unit"],
            "source_value": validated["value"],
        }
    )
    if formatted["status"] == "fail":
        print(formatted["failed_lines"][0])
        return

    print(formatted["output"])


def main() -> None:
    args = parse_args()
    registry = build_registry(args)
    raw = input("Insert value for converting (ex: meter:2.5): ")
    run_conversion(raw, registry, args.format)


if __name__ == "__main__":
    main()
