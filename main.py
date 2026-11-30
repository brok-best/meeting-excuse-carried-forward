"""Write one meeting-skip excuse to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
LINE = "Can't make it; I'm already in the minutes as carried forward."


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
