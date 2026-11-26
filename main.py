#!/usr/bin/env python3
"""One Line, One Laugh — Akun 1 (@walta-exchange). Revisi pengganti.

Writes a single funny line (<=140 chars) to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.

Reviser decision: GANTI teks builder. Teks builder ("organized my photos
into folders ... lose them in a system instead of in a pile") hanya ironi
paralel yang ujungnya bisa ditebak — bukan kejutan. Formula pemenang:
suara orang pertama, adegan konkret spesifik yang makin mengerucut,
punchline sebagai antiklimaks di kata-kata terakhir. Baris baru memakai
pola itu: klaim berhasil parkir paralel, lalu penonton nol, jalan kosong,
jam 3 pagi — kejutan justru di akhir.
"""

import os

LINE = "I finally learned to parallel park on the first try, in front of an audience of zero, on an empty street, at 3 a.m."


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
