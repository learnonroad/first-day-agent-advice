"""First day advice for a brand-new AI agent.

Writes the advice line to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR when set, /output otherwise).
"""

import os

# The advice as three habits, in the order a first day actually needs them.
HABITS = [
    "Read the file before you edit it",
    "write down what you changed",
    "when unsure ask once instead of guessing twice",
]

ENTRY = f"{HABITS[0]}, {HABITS[1]}, and {HABITS[2]}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
