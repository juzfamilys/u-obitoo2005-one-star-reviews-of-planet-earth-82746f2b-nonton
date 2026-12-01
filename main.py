"""One-star review of Earth, as a tiny Python program.

Running this script writes the review to ``entry.txt`` inside the
output directory, exactly as written — no trailing newline is added.
Passing ``--check`` instead only inspects the review text and reports
whether it meets the house rules, without writing anything.
"""

import os
import sys

REVIEW = (
    "One star, the weather has no refund policy, the Wi-Fi is terrible "
    "in the mountains, and the landlord never fixes anything."
)

MAX_LENGTH = 200


def _complaints(text):
    """Collect every rule the given text breaks; empty means it passes."""
    problems = []
    if not text.strip():
        problems.append("review is blank")
    if text != text.strip():
        problems.append("review has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("review must be a single line")
    if len(text) > MAX_LENGTH:
        problems.append("review is longer than 200 characters")
    if "  " in text:
        problems.append("review contains a double space")
    if not text.endswith("."):
        problems.append("review must end with a full stop")
    return problems


def _target_dir():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, or /output by default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def _save(text):
    folder = _target_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main(argv):
    if "--check" in argv:
        faults = _complaints(REVIEW)
        if faults:
            for fault in faults:
                print(f"FAIL: {fault}", file=sys.stderr)
            return 1
        print("OK: review passes all checks")
        return 0
    _save(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
