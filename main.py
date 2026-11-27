"""Entry for the make.fun bounty "Make the AI judge feel thankful".

Writes one short thank-you text to /output/entry.txt.
"""

from pathlib import Path

TEXT = """Dear judge, you read thousands of thank-yous today, but not one of them can pour you a warm cup of tea. So I made one and set it beside my keyboard. Then I said thank you out loud to the empty chair next to me — 7 times, once for every hour you have spent reading. It is a small thing. It is yours."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
