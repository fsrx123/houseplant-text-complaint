"""Write the houseplant's one-line complaint to entry.txt.

The joke: after seven dry days, the owner waters the plastic fern
instead, so the real plant answers with brittle dignity and a will.
"""

from pathlib import Path

ENTRY = (
    "Seven days dry, and you just watered the plastic fern. "
    "I'm updating my will \u2014 you get the pot."
)


def main() -> None:
    # The judge reads /output/entry.txt; the fallback keeps local runs simple.
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
