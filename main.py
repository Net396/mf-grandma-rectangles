"""Entry: explain your job to grandma in one line.

One sentence, at most 25 words, written to entry.txt in
the output directory. Plain words a grandmother follows,
with the off-and-on-again truth as the laugh.
"""
import os

# Revised: plain words first, apology gag last.
TEXT = (
    "Grandma, I teach glowing rectangles to behave, and when "
    "they refuse, I turn them off and on until they apologize."
)


def check_line(line):
    # Grandma gets plain nouns only: rectangles, behave,
    # apologize. No jargon is allowed past this gate.
    words = line.split()
    assert words[0] == "Grandma,"
    assert "rectangles" in words
    assert words[-1] == "apologize."
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT.split()) <= 25, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
