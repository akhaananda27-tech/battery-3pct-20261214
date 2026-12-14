#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "line.txt").read_text(encoding="utf-8").strip().splitlines()[0].strip()
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
