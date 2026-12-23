"""One word for Wi-Fi speed, plus a note of eight words or fewer.

Gate: whole entry 180 chars max; brief wants one unforgettable word
then a punchy note of at most eight words / 100 characters, biggest
instant laugh first, vivid imagery, economy of words.
"""
import os
from pathlib import Path

# (score, word, note) — instant laugh / image / economy.
# "Glacial" + the logo gag wins: everyone has watched a streaming
# logo buffer, and the note is six words with the laugh on "logo".
CANDIDATES = [
    (9, "Glacial", "Netflix buffered through its own logo."),
    (7, "Fossilised", "My router just asked for a landline."),
    (6, "Mummified", "Even the buffering wheel looks tired."),
    (5, "Dialup", "The loading spinner applied for overtime."),
]


def entry():
    _, word, note = max(CANDIDATES)
    assert len(note.split()) <= 8 and len(note) <= 100
    return f"{word}. {note}"


if __name__ == "__main__":
    line = entry()
    assert "\n" not in line and 1 <= len(line) <= 180, len(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
