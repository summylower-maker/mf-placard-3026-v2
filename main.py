"""One-line entry writer for make.fun."""
from pathlib import Path
import os


def main():
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    # Normalize CRLF to LF, then strip trailing blank lines so the output
    # is exactly the entry plus one trailing newline.
    text = raw.replace("\r\n", "\n").rstrip("\n")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
