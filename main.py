"""Name the Final Boss -- THE GODWIDOW.

Writes the boss name to /output/entry.txt (the grader's gate:
UTF-8 text, 1-60 characters, not only white space).

The name: a being who outlived -- or widowed -- the gods themselves.
Two words, spoken as a title: the last encounter is not against a
god, but against the thing the gods did not survive.
"""

from pathlib import Path

NAME = "The Godwidow"


def main() -> None:
    print(NAME)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(NAME + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
