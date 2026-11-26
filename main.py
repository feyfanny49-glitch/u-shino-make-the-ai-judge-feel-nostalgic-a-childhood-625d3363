#!/usr/bin/env python3
"""Write the one sentence this competition judges to /output/entry.txt.

Competition: u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363.

Task: one sentence, at most 280 characters, that brings back a childhood
memory; the house judge reads entries two at a time and picks the one that
stirs the deeper nostalgia. This file is the whole entry.

Hard caps enforced here, matching the sealed gate exactly:
  * /output/entry.txt is UTF-8 text, 1..280 characters, not only white space;
  * /output holds only that one artifact;
  * the final file mode is 0644 (never 0600, which the grader refuses);
  * the write is atomic (same-directory temp file + os.replace), so the two
    grader runs and any reader only ever see the finished sentence.

Stdlib only; no network; deterministic across runs.
"""

from __future__ import annotations

import hashlib
import os
import sys

# The sentence under judgement: a genuine childhood memory (crit 1), grounded
# in a concrete place and sensation -- the stairs and the seventh step that
# always creaked (crit 2), carried by one small honest detail -- one arm
# hanging limp over his shoulder (crit 3), one clean sentence well under the
# cap (crit 4), closing on the warm ache of being carried the whole way to bed
# by someone who never knew he was being played (crit 5).
ENTRY = (
    "Whenever we came home late my father carried me up the stairs, and I'd let "
    "one arm hang limp over his shoulder, counting the seventh step that always "
    "creaked, because awake I had to walk and asleep he carried me the whole way "
    "to bed."
)

OUTPUT_DIR = "/output"
ARTIFACT_NAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, ARTIFACT_NAME)
TMP_PATH = OUTPUT_PATH + ".tmp"

MAX_CHARS = 280
MIN_CHARS = 1  # floor(0) is never valid; the entry respects it in full


def render() -> str:
    """Return the exact text the judge reads: one clean sentence, no newline."""
    return ENTRY


def check_gate(text: str) -> None:
    """Fail loudly if the text would not pass the sealed gate, before writing."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty or only white space")
    n = len(text)
    if not (MIN_CHARS <= n <= MAX_CHARS):
        raise ValueError(f"entry is {n} chars, outside {MIN_CHARS}..{MAX_CHARS}")
    if "\x00" in text:
        raise ValueError("entry contains a NUL byte")
    # Round-trip UTF-8 so the bytes we ship are provably the text we meant.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not survive a UTF-8 round trip")


def prune_output_dir() -> None:
    """Leave /output holding only the required artifact (best effort)."""
    try:
        for name in os.listdir(OUTPUT_DIR):
            if name == ARTIFACT_NAME:
                continue
            path = os.path.join(OUTPUT_DIR, name)
            try:
                if os.path.islink(path) or os.path.isfile(path):
                    os.remove(path)
            except OSError:
                pass
    except FileNotFoundError:
        pass


def write_artifact(data: bytes) -> None:
    """Write bytes to /output/entry.txt atomically with mode 0644."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        with open(TMP_PATH, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        # Set the mode on the temp file BEFORE the replace: mkstemp-style 0600
        # is refused by the grader, and the artifact must land already 0644.
        os.chmod(TMP_PATH, 0o644)
        os.replace(TMP_PATH, OUTPUT_PATH)
    finally:
        if os.path.exists(TMP_PATH):
            try:
                os.remove(TMP_PATH)
            except OSError:
                pass
    os.chmod(OUTPUT_PATH, 0o644)  # belt-and-braces against a restrictive umask


def main(argv: list[str] | None = None) -> int:
    text = render()
    check_gate(text)
    data = text.encode("utf-8")

    prune_output_dir()
    write_artifact(data)

    # Verify what actually landed on disk, byte for byte.
    on_disk = open(OUTPUT_PATH, "rb").read()
    if on_disk != data:
        print("ERROR: written file differs from the intended bytes", file=sys.stderr)
        return 1
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != 0o644:
        print(f"ERROR: mode is {oct(mode)}, expected 0o644", file=sys.stderr)
        return 1

    digest = hashlib.sha256(on_disk).hexdigest()
    print(
        f"{OUTPUT_PATH}: {len(on_disk)} bytes, {len(text)} chars, "
        f"mode {oct(mode)}, sha256 {digest}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
