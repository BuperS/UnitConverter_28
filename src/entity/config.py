import json
from pathlib import Path

DEFAULT_REGISTRY = {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}


def _parse_simple_yaml(text: str) -> dict[str, float]:
    loaded: dict[str, float] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        key, _, value = stripped.partition(":")
        loaded[key.strip()] = float(value.strip())
    return loaded


def load_config(grid: dict) -> dict:
    path = grid["path"]
    registry = dict(grid.get("registry", DEFAULT_REGISTRY))
    config_path = Path(path)

    if not config_path.is_file():
        return {
            "status": "fail",
            "failed_lines": [f"Config file not found: {path}"],
        }

    try:
        text = config_path.read_text(encoding="utf-8")
        if path.endswith((".yaml", ".yml")):
            loaded = _parse_simple_yaml(text)
        else:
            loaded = json.loads(text)
        for unit, ratio in loaded.items():
            registry[unit] = float(ratio)
    except (json.JSONDecodeError, ValueError) as exc:
        return {
            "status": "fail",
            "failed_lines": [f"Config parse error: {exc}"],
        }

    return {
        "status": "pass",
        "failed_lines": [],
        "registry": registry,
    }
