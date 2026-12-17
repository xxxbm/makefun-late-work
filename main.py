"""Late-to-Work Excuse entry: a single line a manager could hear.

The alarm clock becomes the opponent, the staring contest supplies
the ridiculous-but-believable frame, and the timestamp lands the
confession without needing a second sentence.
"""
from pathlib import Path

APOLOGY = "Sorry I'm late"
CONTEST = "my alarm and I had a staring contest"
RESULT = "and it blinked first, at 9:40"

LINE = f"{APOLOGY} — {CONTEST}, {RESULT}."


def sayable_to_a_manager(text: str) -> str:
    """Exactly one line, with the alarm taking its share of blame."""
    if len(text.splitlines()) != 1:
        raise ValueError("one excuse, delivered in one line")
    if len(text) > 200:
        raise ValueError("a manager stops listening after 200 chars")
    if "alarm" not in text.lower() or "late" not in text.lower():
        raise ValueError("the excuse must own the lateness and the alarm")
    return text


def clock_in(text: str) -> Path:
    """Save the line to the judge's folder or a local stand-in."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            card = folder / "entry.txt"
            card.write_text(text + "\n", encoding="utf-8")
            return card
        except OSError:
            continue
    raise OSError("no writable folder for the late excuse")


if __name__ == "__main__":
    excuse = sayable_to_a_manager(LINE)
    print(clock_in(excuse))
    print(excuse)
