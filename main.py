import os

LETTER = "After six years, 2,147 snoozes and not one thank-you, I resign, effective Monday. My replacement, the snooze button, starts untrained - I wish you both the mornings you deserve."

MIN_CHARS = 1
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate_letter(text):
    """Check the letter is 1-199 chars, a single line, and not whitespace-only.

    The gate counts characters, so length is measured on the str, and the
    file must hold exactly this text: no trailing newline or stray spaces.
    """
    if not isinstance(text, str):
        raise ValueError("letter must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"letter must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("letter must be a single line")
    if text != text.strip():
        raise ValueError("letter must not start or end with whitespace")
    if not text.strip():
        raise ValueError("letter must not be only whitespace")
    return text


def write_entry(text, output_dir):
    """Write the validated letter to entry.txt under output_dir.

    Re-reads the file afterwards and refuses to finish unless the bytes on
    disk are exactly the validated letter, so a partial or altered write
    can never pass as a good run.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt on disk does not match the validated letter")
    return path


def main():
    letter = validate_letter(LETTER)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(letter, output_dir)


if __name__ == "__main__":
    main()
