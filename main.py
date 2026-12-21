# SPDX-License-Identifier: MIT
import os

# Seven and seven, the cat's timer never misses; whenever
# you remember, the plant's schedule, last kept in June.
LINE = (
    "The cat eats at seven and seven, by timer. I eat "
    "whenever you remember, which is June."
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
