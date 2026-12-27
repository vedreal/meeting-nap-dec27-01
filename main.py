"""Write the one-line excuse to /output/entry.txt."""
import os

# Winner of a 12-candidate tournament scored against the judge rubric
# (see NOTES.md): visual waking-up detail + fake-logic excuse punch.
LINE = "Sorry, I woke up with the agenda stuck to my cheek, so technically I've absorbed the material."


def main() -> None:
    # Guard the one-line contract before writing: non-empty, within the
    # length limit, no surrounding whitespace, and no embedded newline.
    if not 1 <= len(LINE) <= 160:
        raise ValueError("LINE must be between 1 and 160 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line without surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        written = f.write(LINE)
    if written != len(LINE):
        raise OSError(f"short write: {written} of {len(LINE)} characters")


if __name__ == "__main__":
    main()
