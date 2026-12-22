"""JSON file handling for exchange rates and conversion history."""
import json
from pathlib import Path
from models import ConversionRecord

RATES_PATH = Path("data/rates.json")
HISTORY_PATH = Path("data/history.json")


def load_rates(path: Path = RATES_PATH) -> tuple[dict[str, float], str]:
    """Load exchange rates from a JSON file. Returns (rates_dict, updated_date)."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data["rates"], data.get("updated", "unknown")
    except FileNotFoundError:
        print(f"Warning: {path} not found. Currency conversion disabled.")
        return {}, "unavailable"
    except (json.JSONDecodeError, KeyError) as exc:
        print(f"Warning: Could not read rates from {path}: {exc}")
        return {}, "error"


def load_history(path: Path = HISTORY_PATH) -> list[ConversionRecord]:
    """Load past conversion records from history.json."""
    try:
        with open(path, encoding="utf-8") as f:
            raw_list = json.load(f)
        return [ConversionRecord(**item) for item in raw_list]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, TypeError):
        return []


def save_history(records: list[ConversionRecord], path: Path = HISTORY_PATH) -> None:
    """Save all conversion records to history.json with UTF-8 encoding."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            [r.to_dict() for r in records],
            f,
            indent=2,
            ensure_ascii=False,
        )
