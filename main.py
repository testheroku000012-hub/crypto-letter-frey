"""Write a short letter for a friend after a first crypto mistake.

The letter refuses the apology the friend is rehearsing, names the
quiet minute when a loss starts to feel like a verdict on their
intelligence, and leaves one usable rule behind: decide the loss
you can carry and the reason you would sell while you are calm,
before the next buy, so panic never gets to invent the rules.
"""

from pathlib import Path

LETTER = (
    "Hey,\n"
    "You do not have to explain it perfectly, and you do not have "
    "to earn back my respect. You never spent it.\n"
    "I know that sick, quiet minute when the number stops looking "
    "like money and starts looking like proof you are foolish. It "
    "is not proof. It is what being new feels like in a place "
    "that charges for lessons.\n"
    "Here is the one thing I wish someone had taped to my screen: "
    "before your next buy, while you are calm, write down what "
    "you can afford to lose and what would make you sell. "
    "Panicked-you should not be inventing the rules.\n"
    "Keep going — slower, smaller, and with the rules written first.\n"
    "Close the app tonight. You are still my friend, not a chart.\n"
    "— Me"
)


def main() -> None:
    """Save the letter to /output/entry.txt and print it."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")
    print(LETTER)


if __name__ == "__main__":
    main()
