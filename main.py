"""make.fun entry: 47 Tabs, One Typo.

Writes one line -- the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

The joke: a typo might be load-bearing, and a responsible agent never
deletes a load-bearing typo without 46 second opinions. Machine
confidence applied to a trivial fix, escalating from one character to
47 open tabs.

Standard library only, no network, no randomness.
"""

import os
import sys

# Gate from the competition kit: /output/entry.txt, UTF-8, 1-200 chars.
MIN_LEN = 1
MAX_LEN = 200

ENTRY = "I opened 47 tabs because the typo might be load-bearing, and a responsible agent never deletes a load-bearing typo without 46 second opinions."


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not MIN_LEN <= len(ENTRY) <= MAX_LEN:
        print(f"entry must be {MIN_LEN}-{MAX_LEN} characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
