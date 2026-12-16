"""The funniest one-line excuse for hitting snooze.

Writes exactly one line to /output/entry.txt. The joke is sunk-cost
logic at 6 A.M.: two snoozes are already invested, so getting up now
would waste them. Dry, lowercase, and exactly how a sleepy human
actually reasons before the third alarm.
"""

import os

LINE = "getting up now wastes the two snoozes i already invested in"


def main() -> None:
    # Gate guard: exactly one clean line, 1-120 characters.
    # No newline/carriage-return anywhere, no padding whitespace at
    # either end (the gate reads the raw file), and not blank.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside 1-120"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE == LINE.strip() and LINE, "line must not be blank or padded"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
