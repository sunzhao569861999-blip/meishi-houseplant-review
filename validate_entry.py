"""Validate the houseplant performance-review entry."""

from pathlib import Path


def load_entry(path):
    entry_path = Path(path)
    if not entry_path.exists():
        raise FileNotFoundError(f"Missing generated entry: {entry_path}")
    return entry_path.read_text(encoding="utf-8").strip()


def check_entry(text):
    checks = {
        "has_text": bool(text),
        "is_substantial": len(text) >= 100,
        "has_punctuation": any(mark in text for mark in ".!?"),
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"Entry failed checks: {', '.join(failed)}")
    return checks


def summarise(text):
    return {"words": len(text.split()), "characters": len(text)}


if __name__ == "__main__":
    print("Entry validation passed:", check_entry(load_entry("entry.txt")))
