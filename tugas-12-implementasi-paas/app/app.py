"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "TODO: isi nama kelompok kalian"


@app.route("/")
def index():
    # Waktu diambil di dalam fungsi agar selalu diperbarui setiap request.
    waktu_server = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    return (
        f"<h1>Kelompok: {NAMA_KELOMPOK}</h1>"
        f"<p>Waktu server: {waktu_server}</p>"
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