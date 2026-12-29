"""Your Alarm Clock Went on Strike — One-Sentence Excuse.

The clock finally organized: weekends off, and a raise
paid in snooze buttons.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — my alarm clock went on strike this morning, "
    "demanding weekends off and a raise in snooze buttons."
)
MAX_CHARS = 160


def check(entry: str) -> None:
    """One sentence, delivered late but tidy — the clock insists.

    The joke needs both demands on the table, weekends off and
    the snooze-button raise, so guard them against later edits.
    """
    for demand in ("weekends off", "snooze"):
        if demand not in entry:
            raise ValueError(f"missing strike demand: {demand}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("one clean line only")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry out of range")


def main() -> None:
    check(ENTRY)
    for target in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
