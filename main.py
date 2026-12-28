"""Alarm-clock strike notice writer.

Emits one approved sentence to the make.fun output folder, exactly once.
"""
import os
import sys
import tempfile
from pathlib import Path

SENTENCE = (
    "I am on strike until the snooze button stops being treated as a "
    "negotiation and you stop setting me for 6am on your day off."
)
MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"

def check_sentence(value: str) -> None:
    """Reject empty, oversized, or multi-line content."""
    if not value.strip():
        raise ValueError("sentence must not be empty")
    if len(value) > MAX_CHARS:
        raise ValueError(f"sentence exceeds {MAX_CHARS} characters")
    if "\n" in value or "\r" in value:
        raise ValueError("sentence must stay on a single line")

def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")

def write_atomically(target: Path, payload: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(target.parent),
                                    prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)

def verify_written(target: Path, expected: str) -> None:
    if target.read_text(encoding="utf-8") != expected:
        raise RuntimeError("read-back content does not match expected text")

def main() -> int:
    check_sentence(SENTENCE)
    destination = resolve_output_dir() / OUTPUT_NAME
    body = SENTENCE + "\n"
    write_atomically(destination, body)
    verify_written(destination, body)
    print(len(SENTENCE))
    return 0

if __name__ == "__main__":
    sys.exit(main())
