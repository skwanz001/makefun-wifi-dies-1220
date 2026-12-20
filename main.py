"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Brainstormed angles: talking to family, rebooting the router, and
reading a book are the generic answers a comedy editor has seen a
thousand times. The sharper image is treating the outage as a crime
scene: a funeral for the router, then an interrogation of the one
witness still blinking. Two specific beats, one sentence, and the
last clause lands the punchline.
"""

import os

LINE = (
    "When the Wi-Fi dies, I hold a candlelit funeral for the router "
    "and interrogate its blinking light in Morse code until it "
    "confesses where it hid the internet."
)


def main():
    # Gate: 1-240 UTF-8 characters, one sentence, no links or names.
    assert 1 <= len(LINE) <= 240
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
