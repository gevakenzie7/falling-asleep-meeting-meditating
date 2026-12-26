"""One-line excuse for falling asleep in a meeting.

The denial everyone reaches for -- "I was meditating" -- is only the
setup. The excuse earns its keep in the second beat: the nap had a
price, and he woke up already signed up to present all 40 slides of
Priya's budget cuts. The sting lands on the last word.
"""

from pathlib import Path

CAP = 160

EXCUSE = (
    "I wasn't asleep, I was meditating\u2014and somehow woke up "
    "volunteering to present all 40 slides of Priya's budget cuts."
)


def write_entry() -> Path:
    assert 1 <= len(EXCUSE) <= CAP, f"{len(EXCUSE)} chars, cap is {CAP}"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE, encoding="utf-8")
    return target


def main() -> None:
    path = write_entry()
    print(EXCUSE)
    print(f"{len(EXCUSE)}/{CAP} characters -> {path}")


if __name__ == "__main__":
    main()
