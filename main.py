#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

The pitch plays the absurdity dead straight: a premium snow shovel,
priced at $19, sold to someone crossing a desert — ergonomic grip,
rust-proof blade, every word a real selling point — and the laugh
lands in the last few words, when the shovel doubles as a sunshade
for the buyer's camel. The pair is deliberately not the comb and the
bald man retold: a snow shovel and a desert walker is the unexpected
mismatch, and the camel is the concrete detail that closes the sale.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 199 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# A dead-straight sales pitch for the wrong customer: the shovel is
# named, the $19 price is named, the grip and blade are real reasons
# to buy — and the twist is the last phrase, where the shovel turns
# into a sunshade for the buyer's camel. The mismatch is the joke,
# and the camel is the detail that makes it land.
ENTRY_LINE = (
    "Premium snow shovel, only $19, ergonomic grip, rust-proof "
    "blade, and it doubles as a sunshade for your camel."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: the sales pitch, 1-199 characters."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    # A pitch has to close: the price must be stated as an offer
    # ("only $19"), not buried as a bare number the buyer must find.
    assert "only $19" in line.lower(), "entry must state the price as an offer"
    # A one-breath pitch reads flat with a stumble in the middle: no
    # double space anywhere, and the twist must sit at the very end —
    # the camel is the punchline, so nothing may follow it.
    assert "  " not in line, "entry must not contain a double space"
    assert line.lower().endswith("for your camel."), "entry must end on the twist"
    # The pitch's three beats must all be in the line: the product
    # and its price, a reason to buy, and the camel twist at the end.
    lowered = line.lower()
    assert "snow shovel" in lowered, "entry must name the product"
    assert "$19" in lowered, "entry must name the price"
    assert "camel" in lowered, "entry must land the twist"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # Checked twice over: as text (must equal the line) and as raw bytes
    # (must be the line's UTF-8 bytes and nothing else — no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 199
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
