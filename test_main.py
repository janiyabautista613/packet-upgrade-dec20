# SPDX-License-Identifier: MIT
"""Checks: one sentence, at most 180 characters, written to entry.txt."""

import os
import tempfile
from pathlib import Path

from main import ENTRY, main


def test_entry_shape() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    # One sentence: a single terminal period.
    assert ENTRY.count(".") == 1


def test_writes_output() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            main()
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert written == ENTRY


if __name__ == "__main__":
    test_entry_shape()
    test_writes_output()
    print(f"ok: {len(ENTRY)} chars")
    print(ENTRY)
