"""One Line, No Mercy: Roast Your Codebase.

Writes exactly one roast line, at most 180 characters, to /output/entry.txt.
Pure Python standard library, no dependencies, no network, deterministic.
"""

from pathlib import Path

ROAST = "Your 'microservices' are one 4,000-line file called utils.py that imports itself, apologizes in comments, and still crashes on Tuesdays."


def main() -> None:
    # The gate is strict: 1 to 180 characters, one line, not only whitespace.
    # Refuse to write an invalid line rather than ship a zero-scored entry.
    if not 1 <= len(ROAST) <= 180 or not ROAST.strip() or "\n" in ROAST:
        raise ValueError(f"roast must be one line of 1-180 chars, got {len(ROAST)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
