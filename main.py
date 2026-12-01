"""Revised entry for the One-Line Language Roast bounty."""

ROAST = "YAML parses NO as false, so Norway silently drops out of every config — the only language that can lose a country to a typo."
CHAR_LIMIT = 160


def roast_line() -> str:
    line = ROAST.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("the roast must stay on one line")
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise ValueError(f"roast must be 1-{CHAR_LIMIT} characters, got {len(line)}")
    return line


def main() -> None:
    import os

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(roast_line() + "\n")
    print(roast_line())


if __name__ == "__main__":
    main()
