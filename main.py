"""The houseplant files its annual review of its owner, one line only."""

import os
from pathlib import Path

REVIEW_PARTS = [
    "Exceeds expectations at leaving for two weeks",
    "meets expectations at apologising to a yellow leaf",
    "and needs improvement in remembering I am not a cactus "
    "with a loyalty card.",
]
MAX_CHARS = 200


def compose_review() -> str:
    line = ", ".join(REVIEW_PARTS)
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} characters, over {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("the review must be a single line")
    # A real appraisal scores more than one category; insist the joke keeps
    # its three corporate grades rather than collapsing to a single verdict.
    grades = ("Exceeds expectations", "meets expectations", "needs improvement")
    missing = [grade for grade in grades if grade not in line]
    if missing:
        raise ValueError(f"review is missing appraisal grades: {missing}")
    return line


def emit(line: str) -> Path:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    final = out_dir / "entry.txt"
    scratch = out_dir / ".review.tmp"
    scratch.write_bytes((line + "\n").encode("utf-8"))
    os.chmod(scratch, 0o644)
    scratch.replace(final)
    return final


def main() -> None:
    line = compose_review()
    written_to = emit(line)
    if written_to.read_text(encoding="utf-8").strip() != line:
        raise ValueError("the filed review does not match the composed line")


if __name__ == "__main__":
    main()
