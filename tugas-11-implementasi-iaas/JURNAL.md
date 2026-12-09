# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- **Skenario dipilih & alasan:** Kami memilih skenario pengecekan kondisi layanan secara berkala (*health check*). Alasannya, skenario ini gampang diuji dan hasilnya langsung kelihatan apakah layanan berjalan normal atau sedang bermasalah. Selain itu, skripnya juga dibuat bisa mematikan layanan secara otomatis setelah beberapa kali pengecekan supaya kami bisa membuktikan bahwa sistem pengecekan ini benar-benar bisa mendeteksi saat layanan mati.
- **Cara kerja secara singkat:** Kami memakai sistem Ubuntu penuh (`ubuntu:22.04`) yang dilengkapi beberapa alat bantu seperti `curl`, `python3`, dan `procps`. Saat container dinyalakan, script otomatis jalan, menyalakan server kecil di port 8000, lalu mengeceknya tiap 5 detik. Setelah pengecekan ke-4, server kecil tadi sengaja dimatikan agar terlihat catatan peringatan di file log (`provision.log`).

## Kendala saat build/run
- laptop habis batre (hehe)

## Bukti otomasi berjalan
- **Ringkasan hasil : detail lengkap di folder `bukti/`

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 9 Desember 2026 | Gemini | saya ada tugas tentang simulasi VM Linux pakai Docker, nah menurut anda kenapa skenario health check cocok dipakai dan apakah draf penjelasan cara kerja script saya sudah sesuai dengan isi `Dockerfile` dan `provision.sh`? | AI menjelaskan alasan kemudahan pengujian *health check* secara berkala, memeriksa kesesuaian alur log saat layanan menyala hingga dimatikan pada pengecekan ke-4, serta memberi catatan perbaikan kalimat agar lebih mudah dipahami. | Saya cek ulang alur waktu di kode `provision.sh`, lalu menulis ulang penjelasan pemilihan skenario dan cara kerjanya dengan bahasa laporan saya sendiri di `jurnal.md`. |
| 9 Desember 2026 | Claude | berikan analisis dari beberapa file ini dan buatlah dalam bentuk readme.md (melampirkan `01-docker-build.log`, `02-docker-run.log`, `03-inspeksi-container.txt`, dan `provision.log`) | AI menganalisis log *build* (durasi tiap langkah, bagian terlama ada di unduhan `apt-get`, konversi CRLF) dan urutan waktu *health check* (gangguan terdeteksi ±6 detik, tetapi service tidak dipulihkan). AI juga menganalisis hasil inspeksi: status container tetap `Up` walau service mati, dan kernel container sama dengan kernel host sehingga container bukan VM sungguhan. AI lalu memberi daftar temuan beserta rekomendasi (`HEALTHCHECK`, *restart policy*, `tini`, user non-root) dalam bentuk `README.md`. | Saya mencocokkan angka dan urutan waktu di README dengan log asli. Bagian yang ditandai *(dugaan)* saya ganti dengan isi `Dockerfile` dan `provision.sh` yang sebenarnya. Setelah itu saya memilih temuan yang relevan dan menuliskannya ulang dengan bahasa sendiri di laporan. |
