"""Write one original elevator excuse to output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I stopped between 7 and 8 because Floor 9's toddler licks my buttons, "
    "her dad hits CLOSE DOOR like a slot machine, and I refuse another tasting."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")

    output = Path("output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
