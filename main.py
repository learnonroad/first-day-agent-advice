import os

PARTS = [
    "Read the file before you edit it, write down ",
    "what you changed, and when unsure ask once ",
    "instead of guessing twice.",
]
ENTRY = "".join(PARTS)


def emit_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    emit_entry()
