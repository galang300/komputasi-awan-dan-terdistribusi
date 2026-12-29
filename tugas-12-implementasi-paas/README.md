# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Anggota Kelompok

| Nama | NIM | Kontribusi |
|---|---|---|
| Giriputra Galang Samudra | 103072400131 | ... |
| Vaylan Christopher | 103072400154 | ... |
| Shaqeel Kenzie Ramadhansyah Dirganthara | 103072400061 | ... |

## Link Aplikasi Aktif

https://komputasi-awan-dan-terdistribusi-production.up.railway.app

![Aplikasi live di Railway](bukti/08-aplikasi-live-versi-akhir.png)

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Analisis 1: Tanggung Jawab Kelompok vs Platform
| Aspek | IaaS (Tugas 11) | PaaS (Railway) | Bukti dari proyek kami |
|---|---|---|---|
| OS dan patching | **Kelompok**: memilih image OS, memperbarui paket, memasang patch keamanan | **Platform**: server dan sistem dasarnya dikelola Railway | Tidak ada satu pun langkah pengaturan OS di `JURNAL.md` |
| Runtime Python dan web server | **Kelompok**: memasang Python dan web server, lalu mengaturnya sebagai service | **Berbagi**: Railway memasang Python, kelompok memilih gunicorn dan mengisi start command | Python 3.13 terdeteksi otomatis (`bukti/06-deploy-berhasil-active.png`) |
| Port dan jaringan | **Kelompok**: mengatur firewall, membuka port, mengelola alamat IP | **Berbagi**: Railway memberi nilai `PORT` dan mengarahkan trafik, aplikasi wajib mendengarkan di port itu | Start command `gunicorn app:app --bind 0.0.0.0:$PORT` |
| HTTPS/TLS | **Kelompok**: memasang sertifikat dan memperpanjangnya | **Platform**: sertifikat diterbitkan dan diperpanjang otomatis | Domain dibuat lewat Networking dan langsung memakai `https://` (`bukti/07-aplikasi-live-versi-awal.png`) |
| Deploy ulang dan restart | **Kelompok**: masuk ke server, menarik kode baru, me-restart service | **Berbagi**: Railway menjalankan build dan deploy, kelompok menentukan branch dan healthcheck | Branch `galang`, healthcheck path `/health` |
| Kode, dependensi, konfigurasi | **Kelompok** | **Kelompok** | Build gagal karena spasi di Root Directory (`bukti/05-build-log-spasi-root-directory.png`) |

### Kesimpulan

Perbedaan terbesar ada di lapisan bawah. Pada IaaS, kelompok menerima server kosong, sehingga pembaruan OS, pemasangan Python, pengaturan firewall, dan sertifikat HTTPS menjadi pekerjaan sendiri. Di Railway, kami tidak pernah masuk ke server. Kami cukup menghubungkan repo GitHub, mengisi Root Directory, start command, dan healthcheck, lalu membuat domain. Versi Python dikenali dari kode dan HTTPS langsung aktif. Untuk FoodGo, waktu yang biasanya habis untuk merawat server bisa dipakai menulis fitur.

Namun, PaaS tidak mengambil alih semua tanggung jawab. Build kedua kami gagal karena ada spasi di awal isian Root Directory. Railway menjalankan persis yang kami isi, jadi kesalahan konfigurasi tetap harus kami temukan sendiri dari log. Keamanan kode, pemilihan dependensi, dan penyimpanan rahasia juga tetap milik kami. Inilah inti *Shared Responsibility*: batasnya bergeser ke atas, tetapi tidak hilang. Sebagai gantinya, kami kehilangan sebagian kendali, misalnya tidak bisa mengatur kernel atau sistem host, dan bergantung pada fitur, harga, serta ketersediaan Railway.

## Analisis 2: Library Sistem Operasi Khusus dan Batas PaaS
Library di `requirements.txt` dipasang oleh `pip` ke lingkungan Python, sedangkan library sistem operasi dipasang oleh pengelola paket OS seperti `apt`. Keduanya sering saling bergantung. Contohnya `pytesseract`, library Python untuk membaca teks dari gambar. Paket ini hanya perantara, sedangkan pekerjaan utamanya dilakukan program Tesseract OCR yang harus terpasang di sistem. Menulis `pytesseract` di `requirements.txt` saja tidak membuat Tesseract ikut terpasang.

Waktu munculnya error bergantung pada jenis library. Jika library OS dibutuhkan untuk mengompilasi paket Python, build akan gagal dan aplikasi tidak pernah naik. Pada `pytesseract`, build justru bisa berhasil karena paket Python-nya terpasang normal. Error `TesseractNotFoundError` baru muncul saat fitur OCR dipanggil. Kasus kedua lebih berbahaya, karena endpoint `/health` tetap menjawab `ok` walaupun salah satu fitur sebenarnya rusak.

Kebutuhan seperti ini belum tentu mengharuskan pindah platform. Di Railway, paket `apt` bisa ditambahkan lewat variabel `RAILPACK_BUILD_APT_PACKAGES` untuk tahap build atau `RAILPACK_DEPLOY_APT_PACKAGES` untuk image akhir. Jika kebutuhannya lebih rumit, kami bisa memakai Dockerfile sendiri. Batasnya ada di kernel. Kontainer membawa library dan programnya sendiri, tetapi tetap memakai kernel milik host. Karena itu, kontainer custom cukup untuk Tesseract atau FFmpeg, tetapi tidak cukup untuk driver yang harus dimuat sebagai modul kernel. Untuk kebutuhan itu, IaaS dengan VM lebih tepat karena kami memegang kernel OS-nya.

Misalnya FoodGo ingin menambahkan fitur yang membaca total belanja dari foto struk. Kami akan memilih kontainer custom dengan Dockerfile yang memasang Tesseract dan tetap menjalankannya di Railway. Alasannya, versi Tesseract bisa dikunci, lingkungan lokal dan produksi menjadi sama, serta HTTPS dan deploy tetap diurus platform. Kekurangannya, ukuran image bertambah, build lebih lama, dan pembaruan keamanan base image kini menjadi tanggung jawab kami. Jika kelak FoodGo membutuhkan driver kernel khusus, misalnya untuk perangkat keras tertentu, barulah layanan itu dipindahkan ke IaaS.

### Referensi

- Railway, Build Configuration: https://docs.railway.com/builds/build-configuration
- Railway, Public Networking: https://docs.railway.com/reference/public-networking
- Railway, Security (Shared responsibility): https://docs.railway.com/enterprise/security
- Railpack, Installing Additional Packages: https://railpack.com/guides/installing-packages/
- pytesseract: https://pypi.org/project/pytesseract


## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
