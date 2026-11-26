# Write the contest entry to the configured output path.
import os
from pathlib import Path

TEXT = "The best meal I ever had was hot corned beef on rye the day Grandma got divorced, when we sat on the courthouse steps and she snapped her ring box shut on a dripping half-sour."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))


if __name__ == "__main__":
    main()
