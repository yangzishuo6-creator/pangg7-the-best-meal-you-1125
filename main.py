# Write the single-sentence contest entry as UTF-8 with a trailing newline.
import os
from pathlib import Path

TEXT = "The best meal I ever had was fried bologna on white bread, crisp at the edges, the day Mom read my report card and used it to fan the smoke alarm."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))


if __name__ == "__main__":
    main()
