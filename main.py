"""Write the houseplant's complaint text to the grader's output file."""

import os
from pathlib import Path

# A week unwatered while the fake plant got dusted twice: potpourri.
ENTRY = (
    "A week without water, but you dusted the fake plant twice. "
    "I'm by the window quietly becoming potpourri."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and "potpourri" in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
