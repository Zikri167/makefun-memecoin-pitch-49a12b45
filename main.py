# $47TABS is a fictional memecoin whose supposed backing is the pile of
# browser tabs you swear you will read later. The "audit" is the punchline:
# closing one tab only proves you will immediately open three more.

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

    char_count = len(text)
    if char_count < 1 or char_count > 160:
        raise ValueError(f"entry must be 1-160 characters, got {char_count}")

    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc

    return encoded


def write_entry(encoded):
    """Write the validated bytes to the output file, creating its folder."""
    output_folder = os.path.dirname(OUTPUT_PATH)
    if output_folder:
        os.makedirs(output_folder, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as output_file:
        output_file.write(encoded)


def self_check(expected_bytes):
    """Re-read the output file as bytes and insist it matches exactly."""
    with open(OUTPUT_PATH, "rb") as output_file:
        actual_bytes = output_file.read()
    if actual_bytes != expected_bytes:
        raise RuntimeError(
            f"self-check failed: file holds {actual_bytes!r}, expected {expected_bytes!r}"
        )


def main():
    encoded_entry = validate_entry(ENTRY_TEXT)
    write_entry(encoded_entry)
    self_check(encoded_entry)


if __name__ == "__main__":
    main()
