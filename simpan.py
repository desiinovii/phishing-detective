"""
Fitur simpan jawaban responden (branch fitur-simpan).

Endpoint:
    POST /simpan   -> menyimpan satu jawaban responden (anonim)

Data disimpan sebagai satu baris JSON per responden (format JSON Lines)
di ~/phishing_detective/jawaban.jsonl, di luar folder repo, dengan izin
folder 700 dan izin file 600. Tidak ada nama, IP, atau data pribadi.
"""

import json
import os
import threading
from datetime import datetime

from flask import Blueprint, jsonify, request

bp_simpan = Blueprint("simpan", __name__)

# ---------------------------------------------------------------
# PENGATURAN (samakan dengan fitur-pertanyaan dari d1paly)
# ---------------------------------------------------------------
# ID pertanyaan yang wajib dijawab. Ubah jika ID di fitur-pertanyaan berbeda.
PERTANYAAN = ("q1", "q2", "q3")
NILAI_MIN = 1
NILAI_MAX = 5
SARAN_MAKS = 300  # panjang maksimum kolom saran/komentar (karakter)

FOLDER = os.environ.get("PD_FOLDER", os.path.expanduser("~/phishing_detective"))
FILE_JAWABAN = os.path.join(FOLDER, "jawaban.jsonl")

_kunci = threading.Lock()


def _validasi(data):
    """Kembalikan (jawaban_bersih, saran, pesan_error)."""
    if not isinstance(data, dict):
        return None, None, "Body harus berupa JSON object"

    jawaban = data.get("jawaban")
    if not isinstance(jawaban, dict):
        return None, None, "Field 'jawaban' harus berupa object"

    if set(jawaban) != set(PERTANYAAN):
        return None, None, f"Jawaban harus berisi tepat: {', '.join(PERTANYAAN)}"

    bersih = {}
    for kode in PERTANYAAN:
        nilai = jawaban[kode]
        # bool adalah subclass int di Python, jadi tolak secara eksplisit
        if isinstance(nilai, bool) or not isinstance(nilai, int):
            return None, None, f"Nilai {kode} harus berupa angka bulat"
        if not NILAI_MIN <= nilai <= NILAI_MAX:
            return None, None, f"Nilai {kode} harus {NILAI_MIN}-{NILAI_MAX}"
        bersih[kode] = nilai

    saran = data.get("saran", "")
    if saran is None:
        saran = ""
    if not isinstance(saran, str):
        return None, None, "Field 'saran' harus berupa teks"
    saran = saran.strip()
    if len(saran) > SARAN_MAKS:
        return None, None, f"Saran maksimal {SARAN_MAKS} karakter"

    return bersih, saran, None


def simpan_baris(baris):
    """Tambahkan satu baris JSON ke file jawaban dengan izin 600."""
    os.makedirs(FOLDER, mode=0o700, exist_ok=True)
    os.chmod(FOLDER, 0o700)
    teks = json.dumps(baris, ensure_ascii=False) + "\n"
    with _kunci:
        fd = os.open(FILE_JAWABAN, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as f:
            f.write(teks)
        os.chmod(FILE_JAWABAN, 0o600)


@bp_simpan.post("/simpan")
def simpan():
    data = request.get_json(silent=True)
    jawaban, saran, error = _validasi(data)
    if error:
        return jsonify(status="gagal", error=error), 400

    baris = {
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "jawaban": jawaban,
        "saran": saran,
    }
    try:
        simpan_baris(baris)
    except OSError:
        return jsonify(status="gagal", error="Gagal menyimpan jawaban"), 500

    return jsonify(status="tersimpan")
