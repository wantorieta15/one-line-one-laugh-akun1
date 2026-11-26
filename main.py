#!/usr/bin/env python3
"""One Line, One Laugh — Akun 1 (@walta-exchange).

Writes a single funny line (<=140 chars) to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.

Formula (dari pemenang Laugh Sprint R1 777695 & Zero Use R1 779634):
suara orang pertama, adegan konkret spesifik, punchline di kata-kata terakhir.
"""

import os

LINE = "I finally organized my photos into folders, so now I lose them in a system instead of losing them in a pile."


def build_entry() -> str:
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
