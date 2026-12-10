#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

The entry is one short letter, at most 700 characters, written to
/output/entry.txt. The program is fully deterministic: the same fixed
letter is written on every run, byte for byte.
"""

import os
from pathlib import Path

LETTER = (
    "Hey. I heard what happened, and I'm sorry. I know that sick feeling \u2014 "
    "checking the price again like the number might change its mind. It won't, "
    "and that's the hard part.\n\n"
    "Here's the one thing I wish someone had told me after my first loss: only "
    "put in money you can watch disappear without it changing how you sleep. "
    "I didn't lose because I was stupid. I lost because I needed the money to "
    "come back.\n\n"
    "You didn't break anything that can't be fixed. The money's gone, but you're "
    "still here, and you're smarter than you were yesterday. Take a breath. "
    "We'll figure out the next step together \u2014 slowly this time."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LETTER, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    # Post-write verification: re-read what was written and check the gate
    # the sealed scorer applies (UTF-8 text, 1 to 700 characters, not only
    # whitespace), so a bad write fails loudly here instead of at grading.
    written = entry_path.read_text(encoding="utf-8")
    assert 1 <= len(written) <= 700, f"entry is {len(written)} chars, cap is 700"
    assert written.strip(), "entry must not be only whitespace"
    print(f"wrote {entry_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
