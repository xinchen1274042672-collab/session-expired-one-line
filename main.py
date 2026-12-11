"""One-line popup for the make.fun bounty
"Your Session Has Expired: The One-Line Version That Hurts".

Writes exactly one line to /output/entry.txt (honoring MAKEFUN_OUTPUT_DIR when set)
and prints the same line to stdout.
"""
import os
from pathlib import Path

LINE = (
    "Your session has expired. It's not you, it's us. Actually, it's you. "
    "Log in again and retype the password you just changed."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("wb") as fh:
        fh.write((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
