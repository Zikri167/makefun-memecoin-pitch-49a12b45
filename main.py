import os

# One-Line Memecoin Pitch entry: an invented coin name plus a single
# straight-faced sentence. The joke is the audit: a coin backed by the
# one sock whose partner vanished in the wash, verified by counting to one.
ENTRY_TEXT = "$LEFTSOCK: backed one-to-one by the lone sock in your drawer whose partner vanished in the wash, audited quarterly by opening the drawer and counting to one."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Mirror the sealed gate: UTF-8 text, 1-160 chars, not only whitespace."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-160 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def write_entry(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    text = validate(ENTRY_TEXT)
    write_entry(text)
    # Self-check: what landed on disk must be byte-identical to the entry.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise RuntimeError("written entry differs from the validated text")


if __name__ == "__main__":
    main()
