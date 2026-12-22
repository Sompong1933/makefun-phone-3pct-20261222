#!/usr/bin/env python3
"""Write the dying phone's one line to /output/entry.txt.

The bounty wants a single original funny sentence in English, at most
140 characters, spoken by a phone whose battery just hit 3% and is
about to die, landing on first read. Generic charger pleading loses,
so the line is a tiny last will: a confession to the power bank,
custody arrangements for the flashlight's moths, and a ban on
autocorrect at the funeral. No network, no dependencies.
"""

import os

CONFESSION = "Tell the power bank I meant it"
CUSTODY = "give the flashlight custody of the moths"
BAN = "never let autocorrect read my eulogy"


def build_line() -> str:
    """Assemble the single entry line and enforce the contest gate.

    Gate: /output/entry.txt is UTF-8 text, 1-140 characters, one line.
    """
    line = f"{CONFESSION}, {CUSTODY}, and {BAN}."
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 140, len(line)
    assert "power bank" in line and "moths" in line
    assert "autocorrect" in line and "eulogy" in line
    assert "charger" not in line and "mirror" not in line
    assert "http" not in line and "www." not in line
    # One sentence only: the sole full stop is the final character,
    # so the phone spends its last percent on a single breath.
    assert line.endswith(".") and line.count(".") == 1
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
