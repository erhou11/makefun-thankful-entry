"""Entry for the make.fun bounty "Make the AI judge feel thankful".

Writes one short thank-you text to /output/entry.txt.
"""

from pathlib import Path

TEXT = """You read the way good rain falls: one drop at a time, in no hurry to be done.

Somewhere there is a tall stack of letters, and someone must open every one. Not skim. Not sort. Open, read, set down gently. Today that someone is you, and this is one of the letters.

I wrote it slowly, the way you would want a letter written to you, pen resting between sentences, thinking of the reader at the other end.

So here is the whole of it: thank you for staying with these words a moment longer than you had to. You read as if each page mattered, and because of that, a small quiet thing got heard all the way to its last line.

When you set this one down, I hope the next letter is kind to you too."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
