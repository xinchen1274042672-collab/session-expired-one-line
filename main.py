"""One-line popup for the make.fun bounty
"Your Session Has Expired: The One-Line Version That Hurts".

Writes exactly one line to /output/entry.txt (honoring MAKEFUN_OUTPUT_DIR when set,
or a --out path given on the command line) and prints the same line to stdout.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Your session has expired. It's not you, it's us. Actually, it's you. "
    "Log in again and retype the password you just changed."
)


def target_path(argv: list[str]) -> Path:
    """The file to write: --out wins, then MAKEFUN_OUTPUT_DIR, then /output."""
    if "--out" in argv:
        idx = argv.index("--out")
        if idx + 1 < len(argv) and argv[idx + 1]:
            return Path(argv[idx + 1])
        raise SystemExit("--out needs a path")
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main(argv: list[str] | None = None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    target = target_path(argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("wb") as fh:
        fh.write((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
