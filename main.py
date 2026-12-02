"""Late Line, Big Laugh entry: write the one-line late-for-work excuse."""

import os

LINE = (
    "Traffic, a burst tyre, and a goose blocking the road \u2014 "
    "I can prove the first two, but the goose is still wearing my shoe."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space. Fail loudly rather than shipping a bad entry.
    if not (1 <= len(LINE) <= 140):
        raise SystemExit(f"entry is {len(LINE)} chars, must be 1-140")
    if not LINE.strip():
        raise SystemExit("entry is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
