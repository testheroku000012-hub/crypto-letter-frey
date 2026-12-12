# A letter for the morning after a first crypto mistake.
# It drops the apology, names the shame spiral for what it is,
# and leaves a single rule behind: limits decided while calm.
import pathlib

OPENING = "Hey,"
NO_APOLOGY = (
    "You do not have to explain it perfectly, and you do not "
    "have to earn back my respect. You never spent it."
)
THE_QUIET_MINUTE = (
    "I know that sick, quiet minute when the number stops "
    "looking like money and starts looking like proof you are "
    "foolish. It is not proof. It is what being new feels like "
    "in a place that charges for lessons."
)
THE_RULE = (
    "Here is the one thing I wish someone had taped to my "
    "screen: before your next buy, while you are calm, write "
    "down what you can afford to lose and what would make you "
    "sell. Panicked-you should not be inventing the rules."
)
KEEP_GOING = "Keep going — slower, smaller, and with the rules written first."
TONIGHT = "Close the app tonight. You are still my friend, not a chart."
SIGN_OFF = "— Me"

PARAGRAPHS = [OPENING, NO_APOLOGY, THE_QUIET_MINUTE, THE_RULE, KEEP_GOING, TONIGHT, SIGN_OFF]
LETTER_TEXT = "\n".join(PARAGRAPHS)


def run():
    target = pathlib.Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LETTER_TEXT, encoding="utf-8")
    print(LETTER_TEXT)


if __name__ == '__main__':
    run()
