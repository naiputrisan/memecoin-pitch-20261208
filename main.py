"""Assemble the LeftOnRead pitch and write it to the entry file.

The coin name and the pitch are built from separate fragments so the
line reads as one deadpan sentence when the pieces are joined.
"""

import os

COIN_LEFT = "Left"
COIN_MIDDLE = "On"
COIN_RIGHT = "Read"

CLAIM_OPENING = "is the first coin that gains value"
CLAIM_TRIGGER = "for every minute your message goes unanswered"
PAYOFF = "so being ignored finally counts as passive income"


def coin_name():
    return COIN_LEFT + COIN_MIDDLE + COIN_RIGHT


def build_pitch():
    # The comma rides on the trigger fragment so the payoff clause
    # attaches to it exactly the way a spoken pitch would pause.
    sentence = " ".join(
        [coin_name(), CLAIM_OPENING, CLAIM_TRIGGER + ",", PAYOFF + "."]
    )
    if not 1 <= len(sentence) <= 160:
        raise ValueError("pitch must fit the 1-160 character gate")
    return sentence


def destination():
    preferred = "/output/entry.txt"
    folder = os.path.dirname(preferred)
    if os.path.isdir(folder) and os.access(folder, os.W_OK):
        return preferred
    local = os.path.join(".", "output", "entry.txt")
    os.makedirs(os.path.dirname(local), exist_ok=True)
    return local


def main():
    text = build_pitch()
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
