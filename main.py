"""Write the sharpest one-line commit message for a Friday 5 PM hotfix.

The chosen line names what broke (checkout charging customers twice) and
that it is fixed (patched), and the hour itself (5pm Friday) supplies the
wit -- no pun bolted on, no exclamation, no ticket noise. It is short on
purpose: the tie-break is bytes, smaller wins (47 bytes), and a tired
engineer glancing at the log at 5 PM on a Friday needs the fact, not the
story. The line follows the conventional ``fix:`` subject style so it can
sit in a real shared history without embarrassment. At 47 bytes it also
keeps the byte tie-break on our side.
"""

import os

CHOSEN_LINE = "fix: checkout charged twice; patched 5pm Friday"

MAX_LEN = 100


def validate(line: str) -> str:
    """Return the line if it passes the competition gate, else raise."""
    clean = line.strip()
    if not 1 <= len(clean) <= MAX_LEN:
        raise ValueError("line must be 1-100 characters, got %d" % len(clean))
    if clean != line.strip() or "\n" in clean or "\r" in clean:
        raise ValueError("entry must be exactly one line")
    if not clean.strip():
        raise ValueError("entry must not be only whitespace")
    return clean


def main() -> None:
    line = validate(CHOSEN_LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
