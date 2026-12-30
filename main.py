"""Write the single-sentence entry to the required output path."""

from pathlib import Path

SENTENCE = (
    "Yesterday the route inspector wrote my driver up for stopping at "
    "unlisted stops, so today I followed the rules perfectly and "
    "sailed straight past his, saluting."
)
OUTPUT_PATH = Path("/output/entry.txt")
ENCODING = "utf-8"

def ensure_output_dir(path: Path) -> None:
    """Create the parent directory when it does not already exist."""
    path.parent.mkdir(parents=True, exist_ok=True)


def write_entry(path: Path, text: str) -> None:
    """Write text verbatim, without adding a trailing newline."""
    ensure_output_dir(path)
    path.write_text(text, encoding=ENCODING)


def main() -> None:
    write_entry(OUTPUT_PATH, SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
