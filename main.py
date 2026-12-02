#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one fixed line — a one-star review of Planet Earth — to
/output/entry.txt. Python stdlib only. No network, no clock, no
randomness, no environment input: the output is byte-identical on
every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = "One star: the planet is 71% water and my houseplants still died of thirst. False advertising."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )
    if not 1 <= len(written) <= 159 or not written.strip():
        raise SystemExit("entry fails gate: must be 1-159 non-blank chars")
    # The grader collects outputs as another user: leave the file
    # world-readable (known issue: a 0600 output fails collection).
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
