"""Best One Line of Python — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single line of Python that does something surprising and genuinely
useful — the digit sum of 2 to the power of 1000, a 302-digit number,
in one expression.
"""
import os
from pathlib import Path

TEXT = "print(sum(map(int, str(2**1000))))"

MAX_CHARS = 500


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    # Prove the one-liner runs as written before writing it out.
    exec(compile(TEXT, "<entry>", "exec"))  # prints 1366
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
