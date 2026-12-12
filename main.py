"""One-line entry for Your Dog's One-Line Yelp Review of Living With You."""

import os

LINE = "★★★★☆ Great snacks, terrible walks: he throws the ball, then stares at his phone like it fetched him; would live here again for the couch."
MAX_CHARS = 199


def validate_line(line: str) -> str:
    """Strip and validate the entry line against the character limit."""
    text = line.strip()
    if not text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is over the {MAX_CHARS}-character limit")
    return text


def entry_line() -> str:
    """Return the validated one-line entry."""
    return validate_line(LINE)


def write_entry(line: str, out_dir: str) -> str:
    """Write the line plus a trailing newline to entry.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    line = entry_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(line, out_dir)
    print(line)


if __name__ == "__main__":
    main()
