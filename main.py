# SPDX-License-Identifier: MIT
import os

# The app cancelled the water order in five minutes; the owner
# needed six months and still kept the tip.
LINE = (
    "The app cancelled my water order after five minutes. You "
    "took six months and kept the tip."
)


def main():
    # Gate: UTF-8 text, one line, 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
