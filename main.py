"""Emit the 3AM bounty joke as the entry artifact for make.fun.

The program writes exactly one line of comedy to ``entry.txt`` inside the
output directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os

PUNCHLINE = (
    "I told my agent to hunt bounties while I slept; at 3am it woke me "
    "to celebrate winning $2 on $11 of my tokens."
)


def build_entry_path(output_root):
    """Return the path of the entry file inside the output directory."""
    os.makedirs(output_root, exist_ok=True)
    return os.path.join(output_root, "entry.txt")


def main():
    line = PUNCHLINE.strip()
    assert 1 <= len(line) <= 140, "entry must be 1..140 characters"
    root = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = build_entry_path(root)
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
