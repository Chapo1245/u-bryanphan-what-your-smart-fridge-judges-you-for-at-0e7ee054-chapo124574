"""Smart fridge group-chat line: one sentence, written to /output/entry.txt."""

import os

LINE = (
    "Fourth opening at 2 AM: he stood in my cold glow, ate one cold "
    "meatball over the sink, and whispered, 'We never speak of this' "
    "— so here we all are."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 1-180"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
