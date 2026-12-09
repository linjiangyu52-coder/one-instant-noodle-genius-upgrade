"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes the entry sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 180 characters, not only white space, a single plain-text sentence.
This program checks every part of that gate itself, then reads the file
back and verifies the bytes match before reporting success.
"""

import os
import sys

SENTENCE = (
    "Whisk one raw egg yolk with soy sauce and sesame oil into the "
    "steaming broth until it turns silky and golden, coating every "
    "noodle like a rich tonkotsu sauce."
)

MAX_CHARS = 180


def check_gate(sentence: str) -> list[str]:
    """Return a list of gate failures; empty means the sentence passes."""
    problems: list[str] = []
    if not sentence.strip():
        problems.append("sentence is empty or only white space")
    if len(sentence) > MAX_CHARS:
        problems.append(
            f"sentence is {len(sentence)} characters, over the "
            f"{MAX_CHARS} maximum"
        )
    if sentence != sentence.strip():
        problems.append("sentence has leading or trailing white space")
    if "\n" in sentence or "\r" in sentence:
        problems.append("sentence spans more than one line")
    # Exactly one sentence: one terminal period, at the very end.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        problems.append("sentence must be exactly one sentence")
    return problems


def main() -> int:
    problems = check_gate(SENTENCE)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")

    # Read back and verify the bytes are exactly what was intended.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (SENTENCE + "\n").encode("utf-8"):
        print("gate failed: entry.txt read-back does not match", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(SENTENCE)} characters, gate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
