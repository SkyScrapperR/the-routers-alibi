#!/usr/bin/env python3
"""Entry for make.fun: "The Router's Alibi".

Writes a single comedic line, spoken in the voice of a WiFi router
explaining why it dropped the connection at exactly the wrong moment,
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic. The line is 105
characters, one line, no trailing newline.

The joke: instead of the stock "99% download" outage, the router
confesses it intervened on purpose mid-argument -- then reframes its
whole job in the payoff: keep the peace, not the connection. The
swerve is the laugh, and the router sounds like a person with a
flimsy excuse, not an error message.
"""

import os
import sys

LINE = (
    "You were winning the argument, so I stepped in \u2014 "
    "a router's job is to keep the peace, not the connection."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"line length {len(LINE)} out of range 1-140", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    # Guards against a partial or truncated write being judged instead.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
