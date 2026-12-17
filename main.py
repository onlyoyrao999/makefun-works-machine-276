"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes one line (1-280 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "Because 'works on my machine' is the only true sentence I had: the code "
    "needs my uncommitted file, my mystery env var, and my laptop's exact "
    "mood, and I ran out of README before I ran out of excuses."
)


def validate(text: str, limit: int = 280) -> str:
    """Gate check: single line, non-blank, within the character limit."""
    assert "\n" not in text
    assert 1 <= len(text) <= limit, len(text)
    assert text.strip()
    return text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
