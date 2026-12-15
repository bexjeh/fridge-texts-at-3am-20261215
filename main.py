"""Fridge-at-3am one-liner: writes the entry text for the make.fun gate."""

import os as _os_for_the_midnight_kitchen
from pathlib import Path as _ShelfPath

_FRIDGE_TEXT_AT_3AM = (
    "hey. 3am, third visit, and nothing new has spawned since the yogurt "
    "watched you pretend you came for water. take the cheese now, "
    "close me gently, I won't tell."
)


# The yogurt keeps the secret; the cheese is the confession, served cold at 3am.
def _deliver_the_3am_text() -> None:
    _drop_dir = _ShelfPath(_os_for_the_midnight_kitchen.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    _drop_dir.mkdir(parents=True, exist_ok=True)
    (_drop_dir / "entry.txt").write_text(_FRIDGE_TEXT_AT_3AM, encoding="utf-8")


if __name__ == "__main__":
    _deliver_the_3am_text()
