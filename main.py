"""Emit my one-line excuse for the late-arrival bounty.
Prefers /output/entry.txt in the sandbox; locally it falls
back to output/entry.txt beside this script for easy checks.
"""

from pathlib import Path

# Kept verbatim: the joke lives in the final confession.
LINE = (
    "Sorry, I left on time but my keys were hiding in the fridge "
    "next to the milk, where I definitely didn't put them (I did)."
)
MAX_CHARS = 140


def check_line(line):
    """Guard the format before anything touches disk."""
    assert line, "the excuse must not be empty"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    assert "\n" not in line and "\r" not in line, "must stay on one line"
    assert line == line.strip(), "no stray padding at either end"
    assert "  " not in line, "single spaces only, no accidental doubles"


def pick_target():
    """Prefer the sandbox location, fall back to a local folder."""
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main():
    check_line(LINE)
    target = pick_target()
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {target}")
    print(LINE)


if __name__ == "__main__":
    main()
