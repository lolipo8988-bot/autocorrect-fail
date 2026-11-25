#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the entry line for 'Funniest Autocorrect Fail' to /output/entry.txt.

The competition asks for one single line, 1 to 199 characters, that
reads as a hilarious autocorrect fail and nothing else. The gate
checks that /output/entry.txt is UTF-8 text of 1 to 199 characters
and not only white space.

The output path defaults to /output/entry.txt and can be redirected
with the ENTRY_OUTPUT_PATH environment variable (used only for local
verification runs, so the shared /output is never touched). The
program is deterministic: it assembles the line from its parts,
checks it against the gate's contract, writes it with no trailing
newline, then reads the file back and compares, so a run either
produces exactly the intended bytes or fails loudly.

Revision note: the first draft buried the slip in a comma clause
("I've attached my homework, a fully labelled diagram..."). The
shipped line names the subject up front (biology homework), sets the
attachment off with a colon so the sentence reads like a real
late-homework note to a teacher, and lets the corrected word --
orgasm, where organism was meant -- land as the last word of the
line, with the earnest "fully labeled" detail selling that the
sender never noticed.
"""

import os
import pathlib

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
OUTPUT_ENV_VAR = "ENTRY_OUTPUT_PATH"
MAX_CHARS = 199

# The line, in the order a student would type it: the apology, the
# attachment, and the diagram whose subject autocorrect ruined.
SEGMENTS = (
    "Sorry it's late, Miss Carter \u2014 ",
    "attached is my biology homework: ",
    "a fully labeled diagram of a single-celled orgasm.",
)


def build_entry() -> str:
    text = "".join(SEGMENTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    path = pathlib.Path(os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_PATH))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    if path.read_bytes() != text.encode("utf-8"):
        raise SystemExit("read-back mismatch: file bytes differ from entry")


if __name__ == "__main__":
    main()
