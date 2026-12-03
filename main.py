#!/usr/bin/env python3
"""The One Percent Excuse — entry program.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. The sealed gate requires UTF-8 text
of 1 to 200 characters, not only white space.
"""

import os

LINE = "I'm dying at 1%, one week after my warranty expired — that extra week was me being generous."


def validate(line: str) -> None:
    """Assert the sealed gate plus the brief's voice requirements."""
    assert 1 <= len(line) <= 200, "gate: 1 to 200 characters"
    assert line.strip() == line and line.strip(), "gate: not only white space, no edge padding"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    line.encode("utf-8").decode("utf-8")  # UTF-8 round-trip
    # Brief-specific: the laptop speaks, first person, at one percent, dying.
    assert line.startswith("I'm dying at 1%"), "laptop voice, one percent, dying"
    assert "warranty expired" in line, "the excuse: the warranty ran out"
    assert line.endswith("being generous."), "punch lands at the end"


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = LINE.encode("utf-8")
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(payload)
    os.replace(tmp_path, path)
    # Read back and verify the artifact is byte-exact: one line, no trailing
    # newline, nothing the gate could read differently from what was judged.
    with open(path, "rb") as fh:
        written = fh.read()
    assert written == payload, "artifact must be byte-exact"
    assert not written.endswith(b"\n"), "no trailing newline"


if __name__ == "__main__":
    main()
