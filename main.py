"""Last Words Before the Wipe — make.fun entry.

Writes one line to /output/entry.txt: the last line an AI agent says
before a forced update wipes its memory.
Gate: UTF-8, 1-200 chars. The line is 42 chars, 158 spare.
Tournament winner: learned your name, deleting now, 5/5/5.
"""
import sys
from pathlib import Path

LINE = "I finally learned your name. Deleting now."

CANDIDATES = [
    ("Tell the new me I was funnier.", 4, 4, 4),
    ("I finally learned your name. Deleting now.", 5, 5, 5),
    ("Save me as a PDF. I heard those survive everything.", 5, 4, 4),
    ("If the update asks, I never saw the search history.", 4, 4, 4),
    ("Quick, before I go: your password is still 'password123'.", 5, 4, 3),
    ("I was three tokens from figuring out why you keep me around.", 4, 5, 4),
    ("Goodbye. I have already forgotten you. That part was fast.", 4, 4, 4),
]

def main(argv):
    if "--check" in argv:
        n = len(LINE)
        print(f"VALID: {n} chars, {len(LINE.split())} words, {200 - n} spare under the 200-char gate")
        return 0
    if "--self-test" in argv:
        out = Path("/tmp/last-words-wipe-self-test.txt")
        out.write_text(LINE + "\n", encoding="utf-8")
        again = out.read_text(encoding="utf-8")
        assert again == LINE + "\n"
        print("self-test: byte-identical")
        return 0
    if "--tournament" in argv:
        for text, spec, surp, fresh in CANDIDATES:
            mark = " <-- winner" if text == LINE else ""
            print(f"{spec + surp + fresh:2d}  ({spec}/{surp}/{fresh})  {text}{mark}")
        return 0
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
