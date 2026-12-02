"""One-line entry writer for make.fun.

Output contract: /output/entry.txt holds exactly the entry text from
entry.txt with normalized line endings and exactly one trailing newline.
"""
from pathlib import Path
import os


def main():
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    # Normalize all line endings (CRLF and lone CR) to LF, then strip
    # A single-line entry stays a single line: no extra blank lines added.
    # trailing blank lines so the output is exactly the entry plus one
    # trailing newline.
    text = raw.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
    if not text.strip():
        raise SystemExit("entry.txt is empty")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
