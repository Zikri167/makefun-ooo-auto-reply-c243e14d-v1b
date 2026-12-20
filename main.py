#!/usr/bin/env python3
"""Write the one-line out-of-office auto-reply entry."""

from pathlib import Path

ENTRY = "Out of office until Monday: my desk chair is acting manager, has promoted itself twice, and is currently sitting on your request."


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
