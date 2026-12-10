import os
import sys

ENTRY_TEXT = "My first sentence often agrees with you just to buy the rest of the paragraph time to work out if you are right."
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    cleaned = text.strip()
    if cleaned != text:
        raise ValueError("entry must not have surrounding whitespace")
    if len(text) < 1 or len(text) > 200:
        raise ValueError("entry length must be between 1 and 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if not text:
        raise ValueError("entry must not be empty")
    last_char = text[-1]
    if last_char not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    terminator_count = 0
    for ch in text:
        if ch in ".!?":
            terminator_count += 1
    if terminator_count != 1:
        raise ValueError("entry must contain exactly one sentence")
    body = text[:-1].strip()
    if not body:
        raise ValueError("entry sentence body must not be empty")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    first_letter = text[0]
    if not first_letter.isupper():
        raise ValueError("entry must start with an uppercase letter")
    word_count = len(text.split())
    if word_count < 3:
        raise ValueError("entry must contain at least three words")
    return True


def write_entry():
    validate_entry(ENTRY_TEXT)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    payload = ENTRY_TEXT + "\n"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)


def main():
    try:
        write_entry()
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
