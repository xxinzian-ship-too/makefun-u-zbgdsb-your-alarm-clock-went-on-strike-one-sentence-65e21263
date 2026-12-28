"""One-sentence excuse from an alarm clock on strike.

Writes the sentence to entry.txt inside MAKEFUN_OUTPUT_DIR when that
directory is provided, and reports the sentence length on stdout.
"""

import os

CLAUSES = (
    "I am on strike until the snooze button stops being treated as a negotiation",
    "and you stop setting me for 6am on your day off.",
)


def compose():
    return " ".join(clause.strip() for clause in CLAUSES)


def main():
    sentence = compose()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(sentence + "\n")
    print(len(sentence))


if __name__ == "__main__":
    main()
