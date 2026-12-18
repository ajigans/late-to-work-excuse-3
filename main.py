"""Late-to-work excuse: writes one line to /output/entry.txt."""

import os

LINE = ("I left on time, but my house keys staged a protest and hid "
        "inside the shoe I was already wearing.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 160, "the excuse must fit 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
