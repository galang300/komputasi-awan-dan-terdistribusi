"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify, render_template

app = Flask(__name__)

NAMA_KELOMPOK = "SAYA AKAN LAWANN!!!"
ANGGOTA = [
    "Giriputra Galang Samudra",
    "Vaylan Christopher",
    "Shaqeel Kenzie Ramadhansyah Dirganthara",
]


@app.route("/")
def index():
    # Waktu diambil di dalam fungsi agar selalu diperbarui setiap request.
    return render_template(
        "index.html",
        nama_kelompok=NAMA_KELOMPOK,
        anggota=ANGGOTA,
        waktu=datetime.datetime.now(),
    )


@app.route("/health")
def health():
    # Dipakai untuk mengecek apakah aplikasi masih berjalan.
    return jsonify({
        "status": "ok",
        "timestamp": datetime.datetime.now().isoformat(),
    })


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)