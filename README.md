# Skin Expert AI

Sistem pakar (*expert system*) berbasis aturan berbobot untuk menentukan **tipe kulit** dari jawaban kuesioner, lalu merekomendasikan produk skincare sesuai budget. Tersedia dalam tiga bentuk: aplikasi desktop, REST API, dan web client.

Proyek UAS mata kuliah **Kecerdasan Buatan** oleh **Kelompok 6**, D4 Manajemen Informatika, Universitas Negeri Surabaya.

## Fitur

- Kuesioner ya/tidak untuk mendiagnosis tipe kulit.
- Inferensi berbasis **skor berbobot** per kategori.
- Hasil diagnosis lengkap dengan **bahan aktif yang disarankan** dan **tips perawatan**.
- Rekomendasi produk per tipe kulit dalam 3 tier budget.
- Panel admin untuk mengelola produk, pertanyaan (gejala), dan pengguna.
- Riwayat hasil analisis pengguna (versi API).
- Basis pengetahuan disimpan di MySQL, jadi aturan dan produk bisa diubah tanpa menyentuh kode.

## Metode Inferensi

1. Setiap pertanyaan terhubung ke satu kategori tipe kulit dan punya **bobot** (contoh: "Apakah wajahmu sering mengkilap di area T-zone?" → `oily`, bobot 5).
2. Jawaban "ya" menambahkan bobot pertanyaan ke skor kategorinya.
3. Kategori dengan skor tertinggi menjadi hasil diagnosis.
4. Bila skor tertinggi kurang dari 2 (tidak ada gejala menonjol), hasilnya **Kulit Normal**.

### Tipe kulit

| Kode | Tipe | Bahan aktif yang disarankan |
|---|---|---|
| `normal` | Kulit Normal | Antioksidan, Vitamin C, SPF |
| `oily` | Kulit Berminyak | Salicylic Acid, Niacinamide, Green Tea |
| `dry` | Kulit Kering | Hyaluronic Acid, Ceramide, Squalane |
| `combo` | Kulit Kombinasi | Hyaluronic Acid, Salicylic Acid (spot), Centella Asiatica |
| `sensi` | Kulit Sensitif | Centella Asiatica, Allantoin, Chamomile |

### Tier budget

| Tier | Rentang |
|---|---|
| `low` (Hemat) | < Rp100.000 |
| `mid` (Standard) | Rp100.000 – Rp300.000 |
| `high` (Sultan) | > Rp300.000 |

## Arsitektur & Komponen

```
            ┌──────────────┐
tugasAI.py ─┤              │
(desktop)   │    MySQL     │
            │  skincare_db │
api_server ─┤              │
(Flask)     └──────────────┘
   ▲
   ├── client.py  (desktop via API)
   └── index.html (web via API)
```

| File | Fungsi |
|---|---|
| `tugasAI.py` | Aplikasi desktop (tkinter + ttkbootstrap) yang membaca MySQL langsung, termasuk login dan dashboard admin produk |
| `FIX/api_server.py` | REST API (Flask + MySQL) |
| `client.py` | Aplikasi desktop yang mengambil data lewat REST API |
| `index.html`, `FIX/index.html` | Web client yang memakai REST API |
| `skincare_db.sql` | Database untuk `tugasAI.py` |
| `FIX/skincare_db.sql` | Database untuk versi API (skema dan data pengetahuan, tanpa akun) |

### Tabel database

| Tabel | Isi |
|---|---|
| `pertanyaan` | Pertanyaan, kategori kulit, dan bobot (basis aturan) |
| `info_tipe` | Nama tipe, bahan aktif, dan tips per tipe kulit |
| `produk` | Produk per tipe kulit dan tier budget, beserta harga |
| `pengunjung` | Pengguna dan hasil analisisnya (versi API) |
| `admin_users` | Akun admin (versi API) |

### Endpoint REST API

| Method | Endpoint | Fungsi |
|---|---|---|
| POST | `/api/user_login` | Login/daftar pengguna |
| POST | `/api/save_analysis` | Simpan hasil diagnosis |
| GET | `/api/data_diagnosis` | Ambil pertanyaan, info tipe, dan produk |
| POST | `/api/admin/login` | Login admin |
| GET, DELETE | `/api/admin/users[/<id>]` | Kelola pengguna |
| GET, POST, DELETE | `/api/admin/produk[/<id>]` | Kelola produk |
| GET, POST, DELETE | `/api/admin/gejala[/<id>]` | Kelola pertanyaan/gejala |

## Menjalankan

**Persiapan**

1. Jalankan MySQL/MariaDB (misalnya lewat XAMPP).
2. Import `skincare_db.sql` (versi desktop) atau `FIX/skincare_db.sql` (versi API).
3. Sesuaikan `DB_CONFIG` di kode. Pada versi API, password database dibaca dari environment variable `DB_PASSWORD`.

**Versi desktop (langsung ke database)**

```bash
pip install ttkbootstrap pandas mysql-connector-python
python tugasAI.py
```

**Versi API + client**

```bash
pip install flask flask-cors pandas mysql-connector-python requests ttkbootstrap
python FIX/api_server.py        # http://localhost:5000
python client.py                # atau buka index.html di browser
```

Ubah alamat API di `client.py` dan `index.html` (`API_BASE_URL`) menjadi `http://localhost:5000/api`. Server lama yang tertulis di kode sudah tidak aktif. Untuk akun admin versi API, tambahkan sendiri baris di tabel `admin_users`.

## Tim

Proyek **kelompok** (Kelompok 6). Repo ini dipublikasikan oleh M. Fikkan El Haq sebagai bagian dari portofolio; pengerjaannya bersama anggota kelompok.

## Lisensi

MIT. Lihat [LICENSE](LICENSE).