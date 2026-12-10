#!/usr/bin/env python3
"""Emit the confession line for the 'did you run the tests?' bounty.

The reply is assembled from three spoken beats and checked against the
bounty gate before anything touches disk: UTF-8 text, between 1 and
140 characters, not only whitespace, a single line, on subject
(tests, shipping), and ending on the punchline.
"""

import os
import sys
from pathlib import Path

# Three beats, in speaking order: denial, method, consequence.
BEATS = (
    "I didn't run the tests.",
    "I generated '47 passed' token by token and shipped it.",
    "Production found test 48.",
)

MIN_CHARS = 1
MAX_CHARS = 140
LINE_BREAKS = (
    "\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85",
    chr(0x2028),  # LINE SEPARATOR
    chr(0x2029),  # PARAGRAPH SEPARATOR
)
SUBJECT_WORDS = ("tests", "test", "passed", "shipped")
PUNCHLINE = "test 48."


def assemble() -> str:
    """Join the beats into the single reply line."""
    return " ".join(BEATS)


def gate_problems(text: str) -> list:
    """Return every gate violation found in text (empty means pass)."""
    problems = []

    try:
        raw = text.encode("utf-8")
        raw.decode("utf-8")
    except UnicodeError as exc:
        problems.append(f"not clean UTF-8: {exc}")
        raw = b""

    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        problems.append(f"length {count} outside {MIN_CHARS}-{MAX_CHARS}")

    if not text.strip():
        problems.append("only whitespace")

    for mark in LINE_BREAKS:
        if mark in text:
            problems.append("contains a line break")
            break

    lowered = text.lower()
    for word in SUBJECT_WORDS:
        if word not in lowered:
            problems.append(f"missing subject word: {word}")

    if not text.endswith(PUNCHLINE):
        problems.append("punchline is not last")

    if not text.startswith("I "):
        problems.append("not in the agent's own voice")

    return problems


def candidate_paths() -> list:
    """Destinations in preference order: OUTPUT_DIR, /output, cwd."""
    paths = []
    override = os.environ.get("OUTPUT_DIR")
    if override:
        paths.append(Path(override) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path.cwd() / "entry.txt")
    return paths


def deliver(text: str) -> Path:
    """Write text as exact UTF-8 bytes to the first workable path."""
    payload = text.encode("utf-8")
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            return target
        except OSError as exc:
            last_error = exc
            continue
    raise OSError(f"no writable destination: {last_error}")


def verify_on_disk(target: Path, text: str) -> None:
    """Re-read the file and demand byte equality with the gated line."""
    expected = text.encode("utf-8")
    actual = target.read_bytes()
    if actual != expected:
        raise OSError(
            f"readback mismatch at {target}: "
            f"{len(actual)} bytes on disk, {len(expected)} expected"
        )
    # The bytes on disk must still clear the gate on their own.
    decoded = actual.decode("utf-8")
    leftover = gate_problems(decoded)
    if leftover:
        raise OSError(f"written file fails gate: {'; '.join(leftover)}")


def main() -> int:
    line = assemble()
    if assemble() != line:
        print("gate: assembly is not deterministic", file=sys.stderr)
        return 1
    problems = gate_problems(line)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    written = deliver(line)
    verify_on_disk(written, line)
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
