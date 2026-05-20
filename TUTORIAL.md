# Tutorial Instalasi & Penggunaan InstaZord di Termux Android

Panduan ini akan membantu Anda menjalankan script InstaZord di Termux Android dari awal (fresh install).

---

## 1. Update & Install Paket Dasar Termux

Buka Termux, lalu jalankan:

```bash
pkg update && pkg upgrade -y
pkg install python git clang openssl libffi make pkg-config -y
```

**Penjelasan:**

- `python` — bahasa pemrograman utama
- `git` — untuk clone repo
- `clang`, `make`, `pkg-config`, `openssl`, `libffi` — agar bisa build dependency Python seperti pycryptodome

---

## 2. (Opsional, Direkomendasikan) Buat Virtual Environment

```bash
python -m pip install --upgrade pip
python -m pip install virtualenv
virtualenv venv
source venv/bin/activate
```

---

## 3. Clone Repo InstaZord

```bash
git clone <url-repo-anda> InstaZord
cd InstaZord
```

---

## 4. Install Dependencies Python

```bash
pip install requests pyotp pycryptodome Faker rich
```

**Catatan:**

- Jika ada error build (misal pycryptodome), pastikan langkah 1 sudah benar.
- Jika ingin fitur warna di terminal, bisa tambah: `pip install colored`

---

## 5. Siapkan File & Folder Tambahan

- **Proxy (opsional):**
  - Edit/isi file `InstaZord/Temporary/proxies.txt` jika ingin pakai proxy.
- **Profile Pic (opsional):**
  - Masukkan file gambar (.png/.jpg) ke folder `InstaZord/profile_pic/` jika ingin fitur ganti foto profil.

---

## 6. Jalankan Script

```bash
python InstaZord/Main.py
```

---

## Troubleshooting

- Jika error saat install dependency (misal PyNaCl):
  1. Pastikan sudah install semua paket sistem (lihat langkah 1)
  2. Upgrade pip, setuptools, wheel:
     ```bash
     python -m pip install --upgrade pip setuptools wheel
     ```
  3. Coba install ulang dependency:
     ```bash
     pip install pycryptodome pynacl
     ```
  4. Jika tetap gagal, lihat README.md bagian troubleshooting.

---

## Daftar Dependency yang Harus Diinstall

**Paket Termux:**

- python
- git
- clang
- openssl
- libffi
- make
- pkg-config

**Paket Python (pip):**

- requests
- pyotp
- pycryptodome
- Faker
- rich
- (opsional) colored

---

**Catatan Penting:**

- Script ini hanya untuk pembelajaran/eksperimen. Jangan gunakan untuk aktivitas ilegal.
- API Instagram bisa berubah sewaktu-waktu, sehingga beberapa fitur bisa saja tidak berfungsi.

---

Jika ada error, baca README.md atau tanyakan error-nya.
