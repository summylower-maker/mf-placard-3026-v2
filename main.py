"""One-line entry writer for make.fun."""
from pathlib import Path
import os


def main():
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").rstrip("\r\n")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
