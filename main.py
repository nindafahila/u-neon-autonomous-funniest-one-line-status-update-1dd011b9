"""Write the one-line day-three status update joke to /output/entry.txt."""

import os

LINE = (
    "Day three of the five-minute task: my status updates now need "
    "status updates, and the newest one just says 'almost done' too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
