# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform: **Railway**.
- Alasan: akun Railway sudah ada dan kreditnya masih tersisa.
- Deploy dilakukan lewat dashboard web Railway yang terhubung ke repo GitHub, bukan lewat CLI.

## Uji lokal sebelum deploy
- Versi awal diuji pada 29-12-2026 dengan `python3 app.py` (port 5000) dan `gunicorn app:app` (port 5055). Endpoint `/` dan `/health` sama-sama menjawab HTTP 200.

## Langkah konfigurasi di dashboard (29-12-2026)

| No | Langkah | Nilai | Bukti |
|---|---|---|---|
| 1 | New Project, pilih repo GitHub | `komputasi-awan-dan-terdistribusi` | [01](bukti/01-pilih-repo-github.png) |
| 2 | Service Settings: branch | `galang` | [04](bukti/04-build-gagal-branch-galang.png) |
| 3 | Service Settings: Root Directory | `tugas-12-implementasi-paas/app` | [05](bukti/05-build-log-spasi-root-directory.png) |
| 4 | Service Settings: Custom Start Command | `gunicorn app:app --bind 0.0.0.0:$PORT` | - |
| 5 | Service Settings: Healthcheck Path | `/health` | - |
| 6 | Variables | `TZ=Asia/Jakarta` | - |
| 7 | Deploy sampai status Active | Python 3.13 terdeteksi otomatis | [06](bukti/06-deploy-berhasil-active.png) |
| 8 | Networking: Generate Domain | lihat link aktif di bawah | [07](bukti/07-aplikasi-live-versi-awal.png) |

Service production tetap memakai branch `galang`. Branch `main` hanya untuk mengumpulkan hasil.

## Kendala saat deploy
1. **Push ke GitHub ditolak** (`fetch first`). Branch `galang` di GitHub punya commit yang belum ada di lokal. Diatasi dengan menggabungkan `origin/galang` (tanpa konflik), lalu push ulang.
2. **Path folder dimasukkan ke kolom pencarian repo**, sehingga repo tidak ditemukan ([bukti](bukti/01-pilih-repo-github.png)). Kolom itu untuk nama repo; path folder diisi di Root Directory.
3. **Build pertama gagal** dengan pesan `Railpack failed to prepare the build` ([bukti](bukti/02-build-gagal-branch-main.png)). Railway masih memakai branch `main` dan Root Directory belum diatur.
4. **Salah halaman pengaturan.** Yang terbuka adalah Project Settings ([bukti](bukti/03-project-settings.png)), sedangkan Root Directory ada di Settings milik service.
5. **Build kedua gagal** walau branch sudah `galang` ([bukti](bukti/04-build-gagal-branch-galang.png)). Build log menunjukkan `directory .../ /tugas-12-implementasi-paas/app does not exist` ([bukti](bukti/05-build-log-spasi-root-directory.png)): ada spasi di depan path. Setelah spasi dihapus, deploy berhasil.
6. **File MP3 berada di `templates/`**, padahal Flask menyajikan file seperti audio dari `static/`. File dipindahkan ke `app/static/`.

## Perkembangan aplikasi

| Commit | Isi |
|---|---|
| `f423bdd` | Versi awal: halaman teks dan `/health` |
| `cdd5a6a` | Nama kelompok, anggota, tampilan interaktif, jam server berjalan, tombol cek `/health` |
| `6149082` | Suara pada tombol "Teriakkan lebih keras" |

## Link aplikasi aktif
- https://komputasi-awan-dan-terdistribusi-production.up.railway.app
- Endpoint kesehatan: https://komputasi-awan-dan-terdistribusi-production.up.railway.app/health
- Hasil pengecekan: [halaman](bukti/08-aplikasi-live-versi-akhir.png), [tampilan HP](bukti/09-aplikasi-live-tampilan-hp.png), [`/health`](bukti/10-endpoint-health.png), [respons HTTP](bukti/11-cek-endpoint-live.txt)

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-29 | Claude Code | Baca petunjuk README, uji aplikasi, dan bantu deploy ke Railway | Menguji `/` dan `/health` secara lokal, memberi langkah konfigurasi Railway, dan membaca error dari screenshot | Konfigurasi di dashboard Railway dijalankan sendiri mengikuti langkah tersebut |
| 2026-12-29 | Claude Code | Push branch `galang` yang ditolak | Menggabungkan `origin/galang` lalu melakukan push | Dikerjakan langsung oleh AI |
| 2026-12-29 | Claude Code | Isi nama kelompok dan anggota, buat tampilan lebih interaktif | Menulis `templates/index.html` dan mengubah `app.py` | Kode ditulis oleh AI; nama kelompok, anggota, dan permintaan fitur dari kelompok |
| 2026-12-29 | Claude Code | Putar suara saat tombol "Teriakkan lebih keras" ditekan | Memindahkan MP3 ke `static/` dan menulis kode pemutarnya | Kode ditulis oleh AI; file suara dan ide dari kelompok |
| 2026-12-29 | Claude Code | Isi jurnal, kumpulkan bukti, dan gabungkan ke `main` | Menyusun jurnal ini, menata folder `bukti/`, serta mengambil bukti 08 sampai 11 dari aplikasi live | Teks jurnal disusun oleh AI dari proses yang benar-benar terjadi |
| 2026-12-29 | Claude (chat) | Lengkapi TODO di `app.py` | Mengisi route `/` (nama kelompok, waktu server) dan `/health` (status, timestamp) | Kode ditulis oleh AI |
| 2026-12-29 | Claude (chat) | Analisis 1 (Vaylan): tanggung jawab kelompok vs platform | Membuat kerangka, lalu menulis tabel perbandingan dan 2 paragraf kesimpulan | Draf ditulis oleh AI berdasarkan `JURNAL.md` dan dokumentasi Railway |
| 2026-12-29 | Claude (chat) | Analisis 2 (Kenzie): library OS khusus dan batas PaaS | Membuat kerangka, lalu menulis 4 paragraf dengan contoh Tesseract dan skenario FoodGo | Draf ditulis oleh AI berdasarkan dokumentasi Railway, Railpack, dan pytesseract |
| 2026-12-29 | Claude (chat) | Lengkapi tabel Log Penggunaan AI | Menyusun baris log untuk pemakaian Claude (chat) dan melengkapi baris yang terpotong | Tabel disusun oleh AI |
