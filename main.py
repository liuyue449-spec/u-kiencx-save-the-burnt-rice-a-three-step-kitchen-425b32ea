"""Save the burnt rice: exactly three steps (v2, revised).

Revision notes: v1 ran 298 characters, over the 280-character gate,
so it would have scored invalid. V2 says the same rescue in fewer
words and swaps the bread slice for a damp towel, which lifts the
smoke smell without stealing moisture from the saved grains.
"""
import os

TEXT = """1. Off the heat at once -- never stir, or scorched flavour climbs through the whole pot.
2. Spoon only the pale top rice into a clean bowl, stopping well above the dark, bitter layer.
3. Cover with a damp towel 5 minutes to lift the burnt smell, then fluff gently with a fork.
"""


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT.count("\n") == 3
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
