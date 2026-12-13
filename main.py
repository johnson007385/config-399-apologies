"""Write the one-line config excuse to /output/entry.txt.

Revision: US spelling; the 399/1 split carries the joke, so no extra
clause after "works" — the apology-to-production image closes it.
"""

import os

LINE = (
    "The config isn't 400 lines because Hello World is hard; "
    "399 are me apologizing to production in YAML for the one line that works."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
