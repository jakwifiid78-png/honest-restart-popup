"""The honest restart popup: one line, delivered at the worst possible moment."""
import os

LINE = (
    "RESTART REQUIRED: We knew since Tuesday, but waited for your client "
    "screen-share, unsaved deck and 40 tabs. This update moves one icon "
    "and breaks Print. [Restart now] [Remind me in the Q&A]"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
