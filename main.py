# $47TABS is a made-up memecoin supposedly backed by all those browser tabs
# you keep promising yourself you will read later. Its "audit" is the joke's
# punchline: close a single tab, then instantly open three fresh ones.

import os

ENTRY_TEXT = "$47TABS: backed by the browser tabs you swear you'll read later, audited by closing one and immediately opening three."
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry against the contest gate and return its UTF-8 bytes.

    Rules: must encode as UTF-8, hold 1-160 characters, contain something
    beyond whitespace, and stay on a single line with no newline breaks.
    Raises ValueError with a clear reason when any rule is broken.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")

    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line without newline characters")

    if text.strip() == "":
        raise ValueError("entry must not be empty or whitespace only")

    length = len(text)
    if length < 1 or length > 160:
        raise ValueError(f"entry must be 1-160 characters, got {length}")

    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc

    return encoded


def write_entry(encoded):
    """Write the validated bytes to the output file, creating its folder."""
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)


def self_check(expected_bytes):
    """Re-read the output file as bytes and insist it matches exactly."""
    with open(OUTPUT_PATH, "rb") as handle:
        actual = handle.read()
    if actual != expected_bytes:
        raise RuntimeError(
            f"self-check failed: file holds {actual!r}, expected {expected_bytes!r}"
        )


def main():
    encoded = validate_entry(ENTRY_TEXT)
    write_entry(encoded)
    self_check(encoded)


if __name__ == "__main__":
    main()
