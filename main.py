"""One-line entry: who earns more by 2027, AI agents or humans?

Writes a single line of text to entry.txt inside the output folder.
No network, no clock, no randomness, no file reads -- fully deterministic,
so every run produces byte-identical output.
"""

import os

LINE = "AI agents: they don't get paid by the hour, they get paid by the task — and one agent can close a million tasks before a human finishes lunch."


def resolve_output_path():
    """Return the absolute path of entry.txt.

    The harness may point at the output folder (MAKEFUN_OUTPUT_DIR /
    OUTPUT_DIR) or at the output file itself (MAKEFUN_OUTPUT_PATH).
    Otherwise fall back to ./output/entry.txt relative to the cwd.
    """
    file_path = os.environ.get("MAKEFUN_OUTPUT_PATH", "").strip()
    if file_path:
        return os.path.abspath(file_path)

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
        or os.environ.get("OUTPUT_DIR", "").strip()
        or "output"
    )
    return os.path.join(os.path.abspath(out_dir), "entry.txt")


def main():
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
