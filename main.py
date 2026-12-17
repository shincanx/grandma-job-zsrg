"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (at most 25 words) explaining a modern job so a
grandmother both understands it and laughs.
"""
import os

LINE = (
    "Grandma, I break new phone apps on purpose, "
    "like dropping every plate before the shop sells it, "
    "so yours survives Sunday dinner."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
