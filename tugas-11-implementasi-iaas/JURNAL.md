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
