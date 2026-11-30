"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes a single one-line dating bio, as a robot vacuum, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default: ``/output/entry.txt``).

The bio is a fixed string: the program is deterministic, writes the
same bytes on every run, and never writes into the repository
directory. Python standard library only.
"""

import os

ENTRY = (
    "I suck, I bump into things, and I eat socks \u2014 but I always "
    "come home to recharge. High suction, zero ghosting, unless I'm "
    "stuck under the couch."
)


def build_entry():
    """Assemble the bio from its three beats: the confession, the
    promise, and the punchline."""
    confession = "I suck, I bump into things, and I eat socks \u2014"
    promise = "but I always come home to recharge."
    punchline = "High suction, zero ghosting, unless I'm stuck under the couch."
    return " ".join([confession, promise, punchline])


def validate_entry(text):
    """Check the bio against the gate: 1-160 UTF-8 characters, a
    single line, not only whitespace."""
    assert isinstance(text, str) and text.strip(), "entry is empty"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "\n" not in text, "entry must be a single line"


def main():
    entry = build_entry()
    validate_entry(entry)
    assert entry == ENTRY, "assembled bio drifted from the fixed text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
