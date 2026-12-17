"""Explain a modern job to Grandma in one warm, funny sentence.

The joke is a kitchen-table one: training a chatbot is mostly teaching a
very confident parrot to admit when it does not know something, before it
starts inventing recipes with total confidence. Grandma has met that parrot.
She may have raised a few of us.
"""

from pathlib import Path

LINE = (
    "Grandma, I train AI chatbots \u2014 mostly teaching a very confident "
    "parrot to say 'I don't know' before it invents a soup recipe."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    words = text.split()
    if not text:
        raise ValueError("entry must not be empty")
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words; the limit is 25")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters; the limit is 200")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
