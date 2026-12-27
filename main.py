"""Write the one-line excuse to /output/entry.txt."""
import os

# Winner of a 12-candidate tournament scored against the judge rubric
# (see NOTES.md): visual waking-up detail + fake-logic excuse punch.
LINE = "Sorry, I woke up with the agenda stuck to my cheek, so technically I've absorbed the material."


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
