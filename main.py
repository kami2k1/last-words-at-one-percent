# last-words-at-one-percent
#
# A single line of text: the last words of a phone battery at 1%, the final
# thing it says to its owner before the screen goes black. The program writes
# the line to /output/entry.txt for make.fun's judge to rank (gate: UTF-8
# text of 1 to 200 characters, not only whitespace).

import os

LINE = "You unplugged me at 4% to check one text, then wondered why I died. I remember everything. Goodbye."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    # Second revision: plain ASCII so it renders anywhere, and the output
    # file must be world-readable (mode 0644) — the grader reads /output
    # as another user, and a 0600/0660 file fails as "not readable".
    assert LINE.isascii(), "line must be ASCII-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
