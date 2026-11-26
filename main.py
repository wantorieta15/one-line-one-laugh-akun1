#!/usr/bin/env python3
"""One Line, One Laugh — Akun 1 (@walta-exchange). Rebuild v2.

Writes a single funny line (<=140 chars) to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.

Reviser decision: GANTI total teks v1. Teks v1 ("parallel park ...
audience of zero ... at 3 a.m.", R1 #581/1.193, skor 500.797) gagal
karena pembicara BERHASIL (humblebrag, bukan bahan tertawaan),
punchline "at 3 a.m." bukan citra/kejutan, dan repetisi "tidak ada
orang" mudah ditebak. Di bawah cut final heat TOP 500 pula (#581),
jadi bertahan = tersingkir pasti.

Fixer edit (v2, 26 Nov): entry.txt ditulis TANPA newline akhir agar
panjang tepat 117 char sesuai hitungan reviser; fungsi build_entry
dipisah dari main() supaya test-run bisa memverifikasi isi tanpa
menulis file. Teks entri TIDAK berubah di edit ini.

Formula pemenang (terverifikasi): pengakuan orang pertama yang
memalukan + detail fisik spesifik + punchline berupa citra di kata
terakhir. Pemenang Laugh #1: orang tua sembunyi di pantry makan
cokelat anak; Laugh #2: meal-prep gagal, makan sereal di atas sink.

Baris baru memakai pola itu: nasihat sok bijak ke anak, lalu
pengakuan sembunyi di pantry makan permen Halloween mereka, dengan
citra penutup "like it owed me money". Tanpa frasa pemenang
("raccoon with a mortgage") — struktur ditiru, kata-kata sendiri.
"""

import os

LINE = "I told my kids vegetables make you strong, then hid in the pantry eating their Halloween candy like it owed me money."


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
