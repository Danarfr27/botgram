# InstaZord

Repository ringkas untuk skrip Python terkait pembuatan akun Instagram otomatis (tool internal).

**Catatan Penting:** Gunakan kode ini hanya untuk tujuan pembelajaran atau penelitian. Otomatisasi pembuatan akun, scraping, atau interaksi massal terhadap layanan pihak ketiga (seperti Instagram) dapat melanggar Ketentuan Layanan mereka dan/atau hukum setempat. Penulis/penyedia repo tidak bertanggung jawab atas penyalahgunaan.

**Ringkasan Struktur & File**

- [InstaZord/Main.py](InstaZord/Main.py): Entrypoint utama yang memanggil logika pembuatan akun.
- [InstaZord/Temporary/proxies.txt](InstaZord/Temporary/proxies.txt) : (data teks) daftar proxy (opsional) digunakan oleh skrip.
- [InstaZord/Temporary/Useragent.py](InstaZord/Temporary/Useragent.py): Generator user-agent modern dan helper untuk memindahkan file hasil ke folder `OK`.
- [InstaZord/Temporary/OtomatisA2F.py](InstaZord/Temporary/OtomatisA2F.py): Kelas yang berisi fungsi otomatisasi terkait akun (follow, ganti foto profil, tambah bio, aktifkan 2FA via akun center).
- [InstaZord/Temporary/ENCPwd.py](InstaZord/Temporary/ENCPwd.py): Fungsi enkripsi password untuk format yang dibutuhkan Instagram (menghasilkan payload #PWD_INSTAGRAM).
- [InstaZord/Temporary/Email.py](InstaZord/Temporary/Email.py): Generator email sementara (temp-mail API) untuk registrasi dan mengambil kode konfirmasi.
- [InstaZord/Temporary/Penyimpanan/MainWblock.py](InstaZord/Temporary/Penyimpanan/MainWblock.py): Logika utama pembuatan akun — menyiapkan data, menjalankan alur registrasi, mengecek hasil, dan menyimpan ke folder `OK` atau `CP`.
- [InstaZord/Temporary/Data/data.py](InstaZord/Temporary/Data/data.py): (dipakai oleh banyak modul) berisi import umum, helper, dan konstanta (dipakai sebagai shared context).
- [InstaZord/Temporary/totp_generator.py](Temporary/totp_generator.py): Script kecil untuk menghasilkan kode TOTP (menggunakan `pyotp`) dari input string.

Deskripsi singkat tiap modul:

- `Main.py`: Menjalankan loop utama yang memanggil `CreateIgWblock()`; menyiapkan folder `OK` dan `CP` jika belum ada.
- `Useragent.py`: Membangkitkan User-Agent Instagram bergaya 2025 dan helper untuk memindahkan/mencatat file hasil.
- `OtomatisA2F.py`: Menyediakan beberapa fungsi untuk menindaklanjuti akun setelah registrasi (follow akun dev, ubah foto, tambah bio, aktifkan 2FA melalui Accounts Center API).
- `ENCPwd.py`: Menyediakan metode untuk meminta konfigurasi enkripsi dan merakit password terenkripsi sesuai format Instagram.
- `Email.py`: Menggunakan layanan temp-mail untuk membuat alamat sementara dan mengambil kode verifikasi.
- `Penyimpanan/MainWblock.py`: Orkestrator pembuatan akun (flow step-by-step): registrasi email, verifikasi kode, password, birthday, nama, username, dan create account.
- `totp_generator.py`: Utilitas TOTP (6/8 digit) untuk kebutuhan verifikasi lokal.

Dependencies (overview)

- Sistem (Termux/Android): `python`, `git`, `clang`, `openssl`, `libffi`, `make`/`build tools`.
- Python packages (pip): `requests`, `pyotp`, `pycryptodome`, `Faker`, `rich`, `pyyaml` (opsional), `colored`/console helper jika diperlukan.

Panduan singkat pemasangan di Termux (Android)

1. Update & pasang paket dasar Termux (paket yang direkomendasikan)

```bash
pkg update && pkg upgrade -y
pkg install python git clang openssl libffi make pkg-config -y
```

Keterangan: `clang`, `make`, dan `pkg-config` diperlukan agar paket Python yang memerlukan kompilasi (mis. `pycryptodome`) dapat dibangun di Termux.

2. (Opsional tapi direkomendasikan) Siapkan virtualenv untuk isolasi

```bash
python -m pip install --upgrade pip
python -m pip install virtualenv
virtualenv venv
source venv/bin/activate
```

3. Clone / pindah ke folder proyek

```bash
# jika belum ada repo lokal
git clone <repo-anda> InstaZord
cd InstaZord

# atau jika sudah memakai folder lokal, langsung ke folder
cd /path/ke/InstaZord
```

4. Pasang dependency Python (pip)

```bash
pip install requests pyotp pycryptodome Faker rich
```

Catatan dependency alternatif: bila modul enkripsi memerlukan kompiler, `clang` dan `make` harus sudah terpasang (lihat langkah 1).

5. Siapkan file tambahan dan izin

- Pastikan `Temporary/proxies.txt` ada bila ingin menggunakan proxy.
- Pastikan folder `profile_pic/` berisi gambar .png/.jpg bila ingin fitur ganti profile dipakai.

6. Menjalankan (contoh)

```bash
# jalankan dari folder utama repo
python InstaZord/Main.py
```

Peringatan etika & hukum

- Kode ini berinteraksi langsung dengan endpoint web Instagram dan meniru client; hal ini bisa melanggar Ketentuan Layanan Instagram. Jangan gunakan untuk spamming, pembuatan akun massal untuk tujuan menipu, atau aktivitas ilegal lain. Selalu gunakan untuk eksperimen lokal atau dengan izin.

Jika Anda ingin saya membuat `requirements.txt` atau menambahkan contoh `README` yang lebih ringkas/berbahasa Inggris, beri tahu saya.

**Troubleshooting — PyNaCl build failures on Termux**

Jika saat menjalankan `pip install pynacl` Anda melihat error seperti "Failed building wheel for pynacl" atau "failed-wheel-build-for-install", ikuti langkah-langkah di bawah.

1) Pasang dependency sistem di Termux

```bash
pkg update && pkg upgrade -y
pkg install clang make pkg-config libffi libsodium openssl -y
```

2) Upgrade pip / setuptools / wheel

```bash
python -m pip install --upgrade pip setuptools wheel
```

3) Coba instal PyNaCl versi stabil yang kompatibel

```bash
python -m pip install pynacl==1.5.0
```

4) Jika masih gagal, coba pakai instal dari source (no-binary)

```bash
python -m pip install --no-binary=:all: pynacl==1.5.0 --verbose
```

5) Jika tetap gagal — opsi yang biasanya berhasil:

- a) Gunakan proot-distro (jalankan lingkungan Debian/Ubuntu di Termux) lalu instal dependensi dev dan paket lewat apt. Contoh:

```bash
pkg install proot-distro -y
proot-distro install debian
proot-distro login debian
# di dalam Debian
apt update && apt install python3 python3-venv build-essential libffi-dev libsodium-dev -y
python3 -m pip install --upgrade pip setuptools wheel
python3 -m pip install pycryptodome pynacl requests pyotp Faker rich
```

- b) Atau gunakan Python 3.11 di Termux jika tersedia (beberapa wheel lebih stabil pada 3.11):

```bash
pkg install python=3.11 -y  # jika paket versi ini tersedia
python -m pip install --upgrade pip setuptools wheel
python -m pip install pynacl==1.5.0
```

6) Periksa juga masalah namespace `pycryptodome` vs `pycryptodomex` (sering muncul di Termux)

- Jika kode mengimpor `Cryptodome` (contoh: `from Cryptodome import Random`) tetapi Anda menginstal `pycryptodome`, ubah impor di kode menjadi `from Crypto import Random` dan `from Crypto.Cipher import AES`.
- Alternatif: instal `pycryptodomex` dan sesuaikan impor ke `Cryptodome` namespace.

7) Jika masih gagal, ambil keluaran verbose dan kirimkan ke sini

```bash
python -m pip install pynacl==1.5.0 --verbose 2>&1 | tee pip-pynacl-build.log
```

Lampirkan `pip-pynacl-build.log` atau cuplikan error terakhir — saya bantu analisis.

Catatan: meskipun perbaikan instalasi selesai, tool ini bergantung pada endpoint pihak ketiga (Instagram). Bahkan bila semua dependency terpasang, beberapa bagian script mungkin tidak bekerja karena perubahan API atau proteksi platform.
