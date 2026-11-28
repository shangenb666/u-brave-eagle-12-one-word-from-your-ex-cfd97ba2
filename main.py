"""Write the entry word for make.fun's "One Word From Your Ex" bounty.

Exactly one word, 1 to 24 characters: the word the entrant's ex
would use to describe them. "Unread" -- the ex's verdict on someone
who left every message on read and never answered. It stings because
it is painfully true and the entrant plainly knows it, it needs no
explanation, and no near synonym ("ignored", "silent") carries the
same edge: "unread" is the status line itself, the exact little grey
receipt of a relationship that went unanswered. The program writes
the word to entry.txt under the output directory and nothing else,
so two runs leave byte-identical files. It uses only the standard
library and never touches the network.
"""

import os
import sys
from pathlib import Path

WORD = "Unread"

# One word, no spaces, no punctuation: the whole joke has to land in
# these six letters. Anything longer would need an explanation, and
# a word that needs explaining has already lost to the judge.
MIN_CHARS = 1
MAX_CHARS = 24


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not MIN_CHARS <= len(WORD) <= MAX_CHARS:
        sys.exit("word must be 1 to 24 characters")
    if WORD.split() != [WORD]:
        sys.exit("entry must be exactly one word")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would raise PermissionError and fail the run.
    target.write_text(WORD, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(WORD)} characters, one word)")
