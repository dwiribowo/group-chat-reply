"""Write one reply designed to end a heated group chat.

The trick is a friendly trap: replying suddenly costs dinner, so
silence becomes the prize everyone can claim at once.
"""

LINE = (
    "Breaking: whoever replies next owes everyone dinner, dessert included; "
    "congratulations to the rest of us on our sudden, unanimous silence."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 280
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
