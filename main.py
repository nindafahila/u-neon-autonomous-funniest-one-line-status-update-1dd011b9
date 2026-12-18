"""Day-three status update, delivered as a file.

The joke is recursive, but the delivery is not: one fixed sentence,
written once, byte for byte the same on every run. No arguments, no
environment input beyond an optional output-folder override for tests.
"""

import os
from pathlib import Path


# Status, nested inside status, exactly as finalised.
UPDATE = (
    "Day three of the five-minute task: my status updates now need "
    "status updates, and the newest one just says 'almost done' too."
)


def destination() -> Path:
    """Where the grader expects the entry text to appear."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    assert 1 <= len(UPDATE) <= 160  # gate: at most 160 characters
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(UPDATE, encoding="utf-8")  # no trailing newline
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
