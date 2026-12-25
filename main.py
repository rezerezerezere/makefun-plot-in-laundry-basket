"""Plot in the Laundry Basket: one review of my own 2026, cap-checked."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 140  # assumed brief cap 150; margin kept on purpose


def load_line() -> str:
    line = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert line and "\n" not in line, "the review is a single line"
    assert len(line) <= MAX_CHARS, f"line over {MAX_CHARS} chars"
    assert "Three stars" in line, "the rating opens the review"
    assert "laundry basket" in line, "the hiding place stays specific"
    assert line.endswith("finale."), "the strongest word closes the line"
    return line


def run() -> None:
    line = load_line()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    run()
