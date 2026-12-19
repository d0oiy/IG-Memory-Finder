# IG Memory Finder CLI

Tool Python untuk menelusuri jejak publik username dan memeriksa arsip foto/video lokal yang memang dimiliki atau boleh diakses pengguna.

## Batasan
- Tidak membobol akun, menebak password, melakukan brute force, mencuri cookie/token, atau melewati verifikasi.
- Tidak mengakses konten privat, DM, story privat, atau data server Instagram.
- Pemeriksaan URL profil hanya menguji apakah halaman publik dapat dijangkau; hasil HTTP bukan bukti kepemilikan akun.
- Pencarian gambar membuka mesin pencari publik secara manual.

## Persyaratan
Python 3.10+ (disarankan Python 3.13).

## Instalasi

### Windows CMD / PowerShell
```powershell
cd IG-Memory-Finder
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Git Bash
```bash
cd IG-Memory-Finder
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python main.py
```

## Cara menggunakan
1. Letakkan salinan foto/video milik sendiri ke folder `archive/`, atau pilih folder lain saat diminta.
2. Jalankan `python main.py`.
3. Pilih menu 1 untuk membuat daftar tautan jejak publik.
4. Pilih menu 2 untuk membuka pencarian gambar publik.
5. Pilih menu 3 untuk memindai foto/video lokal dan menghitung SHA-256.
6. Pilih menu 4 untuk membaca metadata EXIF lokal (jika masih ada).
7. Pilih menu 5 untuk membuat laporan di `results/`.

## Privasi
Pemindaian arsip dan EXIF dilakukan secara lokal. Jangan membagikan laporan yang berisi koordinat GPS atau path file pribadi tanpa memeriksanya terlebih dahulu.
