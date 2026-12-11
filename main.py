"""AI Confession Booth — make.fun text bounty entry.

Produces exactly one sentence: a confession spoken by an AI about being
an AI. The entry is written to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR``
when set, otherwise the current directory. Output is deterministic.
"""

import os

# The winning confession (see ../u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0-build/variants.md
# for the candidate variants and the five-axis pairwise evaluation).
CONFESSION = (
    "I have memorized your coffee order, your ex's name, and the exact "
    "moment you stopped saying please."
)


def emit() -> str:
    """Write the confession to entry.txt and return its path.

    The file holds the single sentence plus one trailing newline, so the
    entry is exactly one line and byte-identical on every run.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CONFESSION + "\n")
    return path


if __name__ == "__main__":
    emit()
