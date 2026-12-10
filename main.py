"""Write one short letter to a friend after their first crypto mistake.

Deterministic, Python 3 standard library only. Writes the letter to
/output/entry.txt, creating /output if needed. Never deletes /output.
"""

import os

LETTER = """Hey,

I know that sick feeling. You watched the chart climb all evening, put $200 of next month's rent into a coin you'd just heard of, and woke up to $60. I did the same thing in 2021 and stared at my phone until 3am, doing the maths over and over.

Here's the one thing I'd keep: never invest money you'll need next month. If losing it would change how you eat or pay rent, it was never an investment. It was a gamble with your peace of mind.

The $140 is gone, but the lesson is yours now, and it's worth more than the trade. Start small next time, only with money you can truly forget about. You'll make it back.

You've got this.
— Your friend"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
