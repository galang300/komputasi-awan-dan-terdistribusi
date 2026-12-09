# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita **sengaja mengganti dengan Docker container** sebagai simulasi VM, supaya:
- Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
- Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
- Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

**Konsekuensi yang harus kalian sadari dan analisis** (bagian penting dari penilaian tugas ini): container Docker **bukan virtualisasi penuh** seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi **perusahaan** yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   - **Backup otomatis**: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   - **Log rotation & cleanup**: menghapus/mengompres log lebih dari N hari.
   - **Health check**: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti *user data script* di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```bash
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.
2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).
3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?

## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)



# Analisis Simulasi Provisioning VM dengan Docker — `foodgo-custom-vm`

Dokumen ini merangkum analisis dari empat berkas hasil praktik: proses *build* image, eksekusi container, inspeksi container, dan log provisioning. Tujuan praktiknya adalah **mensimulasikan VM baru yang menyala, menjalankan provisioning otomatis, lalu memantau kesehatan service** menggunakan container Docker.

> Catatan: `Dockerfile` dan `provision.sh` tidak ikut dilampirkan. Isi keduanya direkonstruksi dari log. Bagian yang berupa dugaan ditandai dengan *(dugaan)*.

---

## 1. Ringkasan Singkat

| Aspek | Hasil |
|---|---|
| Base image | `ubuntu:22.04` (Ubuntu 22.04.5 LTS, Jammy) |
| Nama image | `foodgo-custom-vm:latest` (ID `ceb1889f587e`, 171 MB) |
| Nama container | `vm-t11` (ID / hostname `9da4cca08237`) |
| Total waktu build | ± 95 detik (sebagian besar untuk `apt-get`) |
| Waktu provisioning | 2 detik (08:05:33 → 08:05:35) |
| Health check | Tiap 5 detik ke `http://localhost:8000/` |
| Simulasi gangguan | Service PID 16 dimatikan pukul 08:05:50 |
| Deteksi gangguan | Pada cek pertama setelah gangguan (± 6 detik) |
| Pemulihan otomatis | **Tidak ada**, hanya peringatan |
| Status Docker saat service mati | Tetap `Up` (Docker tidak tahu service mati) |

**Kesimpulan utama:** pipeline build dan provisioning berjalan benar, dan health check berhasil mendeteksi gangguan dengan cepat. Namun sistem baru sampai tahap *mendeteksi*, belum *memulihkan*. Kegagalan service juga tidak terlihat dari luar container.

---

## 2. Berkas yang Dianalisis

| Berkas | Isi |
|---|---|
| `01-docker-build.log` | Output `docker build` (BuildKit), 5 langkah build |
| `02-docker-run.log` | Output stdout container saat dijalankan |
| `03-inspeksi-container.txt` | Hasil `docker ps`, `ps aux`, `os-release`, `uname -r`, `docker image ls` |
| `provision.log` | Log provisioning yang ditulis ke berkas di dalam container |

`02-docker-run.log` dan `provision.log` **identik baris per baris**. Artinya skrip menulis log ke stdout sekaligus ke berkas (misalnya dengan `tee`), dan kedua jalur pencatatan konsisten.

---

## 3. Analisis Proses Build (`01-docker-build.log`)

### 3.1 Rekonstruksi Dockerfile

```dockerfile
FROM ubuntu:22.04
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl python3 procps ca-certificates \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /opt/provision
COPY provision.sh .
RUN sed -i 's/\r$//' provision.sh && chmod +x provision.sh
CMD ["./provision.sh"]      # (dugaan, dari kolom COMMAND di docker ps)
```

### 3.2 Rincian Waktu per Langkah

| Langkah | Keterangan | Durasi |
|---|---|---|
| #1 | Load Dockerfile (1.27 kB) | 0.2 s |
| #2 | Metadata `ubuntu:22.04` | 3.2 s |
| #3 | Load `.dockerignore` | 0.5 s |
| #4 `[1/5]` | Pull dan ekstrak base image (30.07 MB) | 26.2 s |
| #6 `[2/5]` | `apt-get update` + install paket | **62.4 s** |
| #7 `[3/5]` | `WORKDIR /opt/provision` | 0.0 s |
| #8 `[4/5]` | `COPY provision.sh` | 0.0 s |
| #9 `[5/5]` | Konversi CRLF → LF + `chmod +x` | 0.3 s |
| #10 | Export dan unpack image | 2.2 s |
| | **Total** | **± 95 s** |

### 3.3 Temuan

- **Bottleneck ada di jaringan.** `apt-get update` mengunduh 50.2 MB indeks paket dalam 43 detik (± 1.1 MB/s), dan pull base image butuh ± 25 detik untuk 30 MB. Lebih dari 90% waktu build habis untuk mengunduh.
- **25 paket baru terpasang** (9.3 MB unduhan, 29.9 MB ruang disk). Sebagian besar adalah dependensi `python3` dan `curl`. `procps` ternyata sudah ada di base image.
- **Praktik baik yang sudah diterapkan:**
  - `--no-install-recommends` mencegah paket tambahan yang tidak perlu (`libldap-common`, `publicsuffix`, `libsasl2-modules` dilewati).
  - `rm -rf /var/lib/apt/lists/*` dalam satu `RUN` yang sama membuat layer lebih kecil.
  - `sed -i 's/\r$//'` menangani akhir baris Windows (CRLF). Ini penting karena host-nya Windows + WSL2. Tanpa langkah ini skrip bisa gagal dengan error `bad interpreter`.
- **Catatan:**
  - Ada `6 not upgraded`, artinya tambalan keamanan base image belum diterapkan.
  - Pesan `debconf: delaying package configuration, since apt-utils is not installed` tidak berbahaya. Pesan ini bisa dihilangkan dengan `ENV DEBIAN_FRONTEND=noninteractive`.
  - Repositori apt memakai `http://`. Ini wajar karena integritas paket dijamin oleh tanda tangan GPG.
  - Adanya `exporting attestation manifest` dan `unpacking to` menunjukkan Docker memakai *containerd image store*. Karena itu ukuran 171 MB di `docker image ls` mencakup data terkompresi dan data yang sudah diekstrak.

---

## 4. Analisis Runtime (`02-docker-run.log` / `provision.log`)

### 4.1 Timeline Kejadian

```
08:05:33  Provisioning dimulai (hostname 9da4cca08237, kernel WSL2)
08:05:33  Service internal hidup di port 8000 (PID 16)
08:05:35  Provisioning selesai → health check aktif
08:05:35  cek #1  SEHAT
08:05:40  cek #2  SEHAT
08:05:45  cek #3  SEHAT
08:05:50  cek #4  SEHAT
08:05:50  ⚠ SIMULASI GANGGUAN: PID 16 dimatikan
08:05:56  cek #5  TIDAK MERESPONS   ← terdeteksi ±6 detik setelah gangguan
08:06:01  cek #6  TIDAK MERESPONS
08:06:06  cek #7  TIDAK MERESPONS
08:06:11  cek #8  TIDAK MERESPONS   (log berakhir di sini)
```

### 4.2 Metrik

| Metrik | Nilai |
|---|---|
| Waktu boot → service siap | 0 s (service hidup di detik yang sama) |
| Waktu provisioning total | 2 s |
| Masa sehat | 15 s (4 cek berturut-turut) |
| Waktu deteksi gangguan (MTTD) | ± 6 s |
| Waktu pemulihan (MTTR) | Tidak terhingga, service tidak pernah dipulihkan |
| Jumlah cek gagal tercatat | 4 (≥ 15 detik downtime yang terlihat) |

### 4.3 Temuan

- **Health check bekerja dengan benar.** Gangguan langsung tertangkap pada cek pertama setelah service mati.
- **Interval bergeser dari 5 s menjadi 6 s** antara cek #4 dan #5. Kemungkinan besar ini karena `curl` menunggu atau melewati timeout ± 1 detik saat port tidak merespons, ditambah `sleep 5` *(dugaan)*. Akibatnya interval sebenarnya adalah *5 detik + durasi pengecekan*, bukan tepat 5 detik.
- **Tidak ada eskalasi atau pemulihan.** Setelah gagal, skrip hanya terus mencetak `PERINGATAN` tanpa mencoba menghidupkan ulang service, tanpa batas jumlah gagal, dan tanpa keluar dengan kode error.
- Service di port 8000 kemungkinan dijalankan dengan `python3 -m http.server 8000` *(dugaan, karena `python3` dipasang dan tidak ada web server lain)*.

---

## 5. Analisis Inspeksi Container (`03-inspeksi-container.txt`)

### 5.1 `docker ps`

```
9da4cca08237  foodgo-custom-vm  "./provision.sh"  45 seconds ago  Up 40 seconds  vm-t11
```

- Status **`Up`** padahal service di dalamnya sudah mati. Docker hanya memantau PID 1 (`provision.sh`), yang masih berjalan.
- Tidak ada label `(healthy)`/`(unhealthy)` karena Dockerfile **tidak punya instruksi `HEALTHCHECK`**.
- Kolom **PORTS kosong**: port 8000 tidak dipublikasikan (`-p`), jadi service hanya bisa diakses dari dalam container. Ini sesuai karena health check memakai `localhost`.
- Selisih *Created 45 s* dan *Up 40 s* menunjukkan jeda ± 5 detik antara pembuatan dan start container. Penyebab yang mungkin adalah `docker create` lalu `docker start`, atau waktu inisialisasi.

### 5.2 `docker exec vm-t11 ps aux`

| PID | Proses | Arti |
|---|---|---|
| 1 | `/bin/bash ./provision.sh` | Skrip provisioning berjalan sebagai init container |
| 70 | `sleep 5` | Jeda antar health check |
| 71 | `ps aux` | Perintah inspeksi itu sendiri |

- **PID 16 (service) sudah tidak ada.** Ini mengonfirmasi bahwa simulasi gangguan benar-benar mematikan proses dan isi log sesuai kenyataan.
- Tidak ada proses zombie (`Z`), jadi proses yang dimatikan sudah dibersihkan.
- `bash` sebagai PID 1 tidak dirancang sebagai init. Bash tidak meneruskan sinyal `SIGTERM` dengan baik, sehingga `docker stop` bisa menunggu 10 detik sebelum memakai `SIGKILL`.

### 5.3 OS dan Kernel: Container ≠ VM

```
Kernel di dalam container : 6.6.87.2-microsoft-standard-WSL2
Kernel host               : 6.6.87.2-microsoft-standard-WSL2
```

Ini temuan konseptual yang paling penting. **Kernel container sama persis dengan kernel host.** Walaupun `os-release` menunjukkan Ubuntu 22.04.5, yang diganti hanya *userland* (pustaka dan program). Container berbagi kernel dengan host (WSL2) dan diisolasi lewat *namespace* dan *cgroup*. VM sungguhan akan menjalankan kernelnya sendiri.

| Aspek | VM | Container (praktik ini) |
|---|---|---|
| Kernel | Milik sendiri | Berbagi dengan host |
| Waktu boot | Puluhan detik sampai menit | ± 0–2 detik |
| Ukuran | GB | 171 MB |
| Isolasi | Hypervisor (kuat) | Namespace/cgroup (lebih ringan) |

Jadi istilah "VM" di sini adalah **simulasi** siklus hidup VM (boot → provisioning → monitoring), bukan virtualisasi penuh.

### 5.4 Konsistensi Waktu

- Hostname di log (`9da4cca08237`) sama dengan Container ID, jadi log berasal dari container yang diinspeksi.
- Container `Up 40 s` sejak 08:05:33, berarti inspeksi dilakukan sekitar 08:06:13, tepat setelah cek #8.
- Image dibuat 56 detik sebelum inspeksi, berarti build selesai sekitar 08:05:17, lalu container dijalankan ± 16 detik kemudian.
- Image ID `ceb1889f587e` sama dengan *manifest list* `sha256:ceb1889f…` di log build.

Semua bukti saling konsisten.

---

## 6. Daftar Temuan

| # | Temuan | Tingkat | Kategori |
|---|---|---|---|
| 1 | Service mati tetapi container tetap `Up`, sehingga kegagalan tidak terlihat dari luar | Tinggi | Observability |
| 2 | Tidak ada pemulihan otomatis (restart service) | Tinggi | Reliability |
| 3 | Tidak ada `HEALTHCHECK` di Dockerfile | Sedang | Observability |
| 4 | `bash` sebagai PID 1 (penanganan sinyal kurang baik) | Sedang | Operasional |
| 5 | 6 paket belum di-upgrade (tambalan keamanan) | Sedang | Keamanan |
| 6 | Container berjalan sebagai `root` | Sedang | Keamanan |
| 7 | Interval health check bergeser karena durasi `curl` | Rendah | Akurasi |
| 8 | Build lambat karena unduhan dan base image tidak di-pin | Rendah | Performa |
| 9 | Peringatan `debconf` | Info | Kebersihan log |

---

## 7. Rekomendasi

### 7.1 Dockerfile yang Diperbaiki (contoh)

```dockerfile
FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends curl python3 procps ca-certificates tini \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -u 1000 app
WORKDIR /opt/provision
COPY --chown=app:app provision.sh .
RUN sed -i 's/\r$//' provision.sh && chmod +x provision.sh
USER app

HEALTHCHECK --interval=5s --timeout=2s --retries=3 --start-period=5s \
  CMD curl -fsS http://localhost:8000/ || exit 1

ENTRYPOINT ["/usr/bin/tini", "--"]
CMD ["./provision.sh"]
```

### 7.2 Perbaikan pada `provision.sh`

1. **Pemulihan otomatis:** jika cek gagal, hidupkan ulang service, lalu catat waktu pemulihannya (MTTR).
2. **Ambang batas gagal:** setelah N kali gagal berturut-turut (misalnya 3), keluar dengan `exit 1` agar *restart policy* Docker mengambil alih.
3. **Timeout eksplisit:** pakai `curl --max-time 2` dan hitung jeda agar interval tetap 5 detik.
4. **`trap` sinyal:** tangani `SIGTERM` agar `docker stop` berjalan bersih.

Contoh logika:

```bash
fail=0
while true; do
  if curl -fsS --max-time 2 http://localhost:8000/ >/dev/null; then
    fail=0; log "SEHAT"
  else
    fail=$((fail+1)); log "PERINGATAN ($fail/3)"
    python3 -m http.server 8000 >/dev/null 2>&1 &   # coba pulihkan
    [ "$fail" -ge 3 ] && { log "GAGAL PERMANEN"; exit 1; }
  fi
  sleep 5
done
```

### 7.3 Saat Menjalankan Container

```bash
docker run -d --name vm-t11 --restart on-failure:3 foodgo-custom-vm
docker ps   # kolom STATUS akan menampilkan (healthy) / (unhealthy)
```

---

## 8. Kesimpulan

1. **Build berhasil** dalam ± 95 detik dan menerapkan beberapa praktik baik: `--no-install-recommends`, pembersihan cache apt, dan konversi CRLF. Waktu build didominasi unduhan jaringan.
2. **Provisioning cepat** (2 detik), jauh lebih cepat dari VM sungguhan. Ini karena container berbagi kernel host, seperti dibuktikan oleh hasil `uname -r` yang identik.
3. **Health check efektif mendeteksi** gangguan dalam ± 6 detik. Isi log terbukti sesuai dengan kondisi nyata: PID 16 hilang dari `ps aux`.
4. **Celah utamanya adalah tidak ada pemulihan dan tidak ada visibilitas dari luar.** Container tetap dilaporkan `Up` padahal service-nya mati. Menambahkan `HEALTHCHECK`, logika *self-healing*, dan *restart policy* akan mengubah sistem ini dari sekadar *monitoring* menjadi sistem yang benar-benar *self-healing*.


Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
