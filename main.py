"""Life With AI Assistants entry for the make.fun mini.

Writes one original funny line about daily life with AI assistants
to /output/entry.txt. The bounty gate is UTF-8 text of 1-140
characters, not only white space.

The joke is the familiar over-planning turn: a request for a tiny
break comes back as a scheduled wellness programme, complete with
emotional closure, so the break itself now needs a break.
"""

from pathlib import Path

LINE = (
    "I asked my AI for a five-minute break; it scheduled water, "
    "sunlight and emotional closure, so I now need a break "
    "from the break."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Check the line against the gate before anything is written."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing space")
    encoded = line.encode("utf-8")
    if encoded.decode("utf-8") != line:
        raise ValueError("entry must round-trip as UTF-8")
    if not line.isascii():
        raise ValueError("entry is kept to plain ASCII on purpose")
    return line


def main():
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != line + "\n":
        raise RuntimeError("read-back check failed: file differs")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
