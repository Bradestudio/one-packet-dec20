"""One Packet, One Genius Upgrade.

Writes one sentence of at most 180 characters to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

LINE = (
    "Whisk 1 egg yolk with 1 tbsp Kewpie mayo and grated garlic, then "
    "stream in the steaming broth: it emulsifies into silky, glossy, "
    "tonkotsu-rich soup that coats every strand."
)


def check(line):
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(line) <= 180, len(line)
    assert line.strip() == line
    assert line.endswith(".")
    assert line.count(".") == 1  # one sentence
    line.encode("utf-8")


def main():
    check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
