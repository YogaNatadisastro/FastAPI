# FastAPI Mental Health Assessment — Backend

Backend API berbasis **FastAPI** untuk layanan *mental health assessment* (penilaian kesehatan mental). Proyek ini menyediakan fitur autentikasi pengguna berbasis JWT, pengelolaan sesi assessment **GAD-7** dan **HADS**, pengambilan daftar pertanyaan, serta ringkasan jumlah pasien per psikolog/psikiater.

Panduan ini disusun secara bertahap agar mudah diikuti oleh siapa pun—termasuk pemula—di **Windows**, **macOS**, maupun **Linux**.

---

## Tech Stack

- **Bahasa:** Python 3.10+
- **Web Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **Database:** MySQL
- **ORM & Driver:** SQLAlchemy / SQLModel, PyMySQL, aiomysql
- **Migrasi Database:** Alembic
- **Konfigurasi Environment:** Pydantic Settings (`python-dotenv`)
- **Keamanan:** JWT (`python-jose`), Hashing Password (`passlib` / `bcrypt`)
- **Testing:** Pytest

---

## Struktur Proyek

```text
FastAPI/
├── alembic/              # File konfigurasi & riwayat migrasi database (Alembic)
│   └── versions/         # Daftar skrip migrasi tabel database
├── core/                 # Utilitas inti aplikasi (mis. keamanan/konfigurasi)
├── database/
│   ├── config/           # Pengaturan koneksi database & pembacaan .env (config.py)
│   └── models/           # Model tabel database (SQLAlchemy/SQLModel)
├── routes/               # Endpoint API (auth, assessment, question, general)
├── schemas/              # Skema validasi request & response (Pydantic)
├── services/             # Logika bisnis utama aplikasi
├── tests/                # Kumpulan pengujian otomatis (Pytest)
├── utils/                # Fungsi pembantu (helper)
├── .env                  # (Dibuat sendiri) Variabel lingkungan & rahasia aplikasi
├── alembic.ini           # Konfigurasi utama Alembic
├── API_DOCUMENTATION.md  # Dokumentasi lengkap daftar endpoint & contoh payload
├── main.py               # Titik masuk (entry point) aplikasi FastAPI
├── pytest.ini            # Konfigurasi Pytest
└── requirements.txt      # Daftar library Python yang dibutuhkan
```

---

## Prasyarat (Software yang Perlu Diinstal)

Sebelum menjalankan proyek, pastikan Anda sudah menginstal 3 software berikut di laptop Anda:

1. **Git** — untuk mengunduh (*clone*) kode proyek.
2. **Python 3.10 atau lebih baru** — untuk menjalankan kode backend.
3. **MySQL Server** — sebagai database penyimpanan data.

> **Cara membuka Terminal:**
> - **Windows:** Tekan tombol `Windows`, ketik `Command Prompt` atau `PowerShell`, lalu tekan `Enter`.
> - **macOS:** Tekan `Cmd + Space`, ketik `Terminal`, lalu tekan `Enter`.
> - **Linux:** Tekan `Ctrl + Alt + T`.

### 1. Instalasi Git

- **Windows:**
  1. Unduh installer dari [git-scm.com/download/win](https://git-scm.com/download/win).
  2. Jalankan installer dan klik **Next** hingga selesai (pengaturan bawaan sudah aman).
- **macOS:**
  - Jalankan di Terminal:
    ```bash
    brew install git
    ```
  - *(Jika belum punya Homebrew, instal dulu sesuai petunjuk di [brew.sh](https://brew.sh), atau jalankan `xcode-select --install`.)*
- **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt update && sudo apt install -y git
  ```

Verifikasi instalasi Git:
```bash
git --version
```

### 2. Instalasi Python 3.10+

- **Windows:**
  1. Unduh Python dari [python.org/downloads](https://www.python.org/downloads/).
  2. **PENTING:** Saat layar instalasi pertama muncul, **centang kotak `"Add Python to PATH"`** (atau `"Add python.exe to PATH"`) di bagian bawah sebelum mengklik **Install Now**.
- **macOS:**
  ```bash
  brew install python
  ```
- **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt update && sudo apt install -y python3 python3-venv python3-pip
  ```

Verifikasi instalasi Python:
- **Windows:**
  ```cmd
  python --version
  ```
- **macOS & Linux:**
  ```bash
  python3 --version
  ```

### 3. Instalasi MySQL Server

- **Windows:**
  Pilih salah satu cara berikut:
  - **MySQL Installer (Resmi):** Unduh dari [dev.mysql.com/downloads/installer](https://dev.mysql.com/downloads/installer/). Saat instalasi, catat **password `root`** dan **port** yang digunakan (umumnya `3306`).
  - **XAMPP / Laragon (Alternatif praktis):** Jika Anda sudah memakai XAMPP atau Laragon, cukup aktifkan modul **MySQL** dari panel kontrolnya. (Biasanya user default adalah `root`, password kosong `""`, port `3306`.)
- **macOS:**
  ```bash
  brew install mysql
  ```
- **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt update && sudo apt install -y mysql-server
  ```

---

## Panduan Instalasi & Menjalankan Proyek (Bertahap)

Ikuti langkah 1 sampai 7 secara berurutan.

### Langkah 1: Clone Repository

Buka Terminal, arahkan ke folder tempat Anda ingin menyimpan proyek (misalnya `Documents`), lalu jalankan:

```bash
git clone https://github.com/YogaNatadisastro/FastAPI.git
cd FastAPI
```

Sekarang Anda sudah berada di dalam folder utama (*root*) proyek `FastAPI`.

---

### Langkah 2: Buat & Aktifkan Virtual Environment (`venv`)

*Virtual environment* berguna agar library proyek ini terisolasi dan tidak bentrok dengan proyek Python lain di laptop Anda.

#### Windows (Command Prompt / CMD)
```cmd
python -m venv venv
venv\Scripts\activate
```

#### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
> **Catatan PowerShell:** Jika muncul error merah seperti *"running scripts is disabled on this system"*, jalankan perintah berikut **satu kali saja**, lalu ulangi perintah aktivasi di atas:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

#### macOS & Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

**Tanda berhasil:** Di bagian paling kiri baris terminal Anda akan muncul teks `(venv)`.

> Pastikan `(venv)` selalu aktif setiap kali Anda menjalankan perintah Python, `pip`, `alembic`, `uvicorn`, atau `pytest`.

---

### Langkah 3: Instalasi Dependensi

Perbarui `pip` dan instal semua library yang tercantum di `requirements.txt`:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Tunggu hingga proses unduh dan instalasi selesai tanpa error.

---

### Langkah 4: Siapkan Database MySQL

#### 4A. Pastikan Service MySQL Sedang Berjalan

- **Windows:**
  - Jika memakai **XAMPP/Laragon**: klik tombol **Start** pada MySQL.
  - Jika memakai **MySQL Installer**: buka `Services` (tekan `Win + R`, ketik `services.msc`), cari **MySQL80** (atau nama serupa), pastikan statusnya **Running**.
- **macOS:**
  ```bash
  brew services start mysql
  ```
- **Linux (Ubuntu/Debian):**
  ```bash
  sudo systemctl start mysql
  sudo systemctl enable mysql
  ```

#### 4B. Buat Database Baru

Masuk ke MySQL melalui terminal (atau lewat phpMyAdmin / MySQL Workbench / DBeaver):

- **Windows / macOS / Linux (via CLI):**
  ```bash
  mysql -u root -p
  ```
  *(Jika di Linux muncul `Access denied for user 'root'`, coba gunakan `sudo mysql`.)*

Setelah masuk ke prompt `mysql>`, buat database bernama `bai_db`:

```sql
CREATE DATABASE bai_db;
EXIT;
```

---

### Langkah 5: Membuat dan Mengonfigurasi File `.env`

File `.env` adalah file teks biasa yang menyimpan pengaturan rahasia dan koneksi database di laptop Anda sendiri (seperti password database dan kunci enkripsi JWT). File ini **tidak ikut di-upload ke Git** (sudah terdaftar di `.gitignore`) demi keamanan.

#### 5A. Cara Membuat File `.env`

Pastikan file `.env` berada di **folder utama proyek** (`FastAPI/.env`), sejajar dengan `main.py` dan `requirements.txt`.

Anda dapat membuatnya dengan salah satu cara berikut:
- **Melalui VS Code:** Klik kanan pada area kosong di panel Explorer folder utama `FastAPI` → pilih **New File** → beri nama `.env`.
- **Melalui Terminal:**
  - **Windows (CMD):**
    ```cmd
    type nul > .env
    ```
  - **Windows (PowerShell):**
    ```powershell
    New-Item -Path ".env" -ItemType File
    ```
  - **macOS & Linux:**
    ```bash
    touch .env
    ```

#### 5B. Generate `SECRET_KEY` yang Aman

Jalankan perintah berikut di terminal untuk membuat string acak yang aman sebagai `SECRET_KEY`:

- **Windows:**
  ```cmd
  python -c "import secrets; print(secrets.token_hex(32))"
  ```
- **macOS & Linux:**
  ```bash
  python3 -c "import secrets; print(secrets.token_hex(32))"
  ```

Salin hasil string acak yang muncul (64 karakter huruf & angka).

#### 5C. Isi File `.env`

Salin template berikut ke dalam file `.env`, lalu sesuaikan nilainya dengan konfigurasi MySQL di laptop Anda:

```env
# Konfigurasi Database MySQL
DB_USER=root
DB_PASSWORD=password_mysql_anda
DB_HOST=localhost
DB_PORT=3306
DB_NAME=bai_db

# Konfigurasi Keamanan & JWT
SECRET_KEY=tempel_hasil_generate_secret_key_di_sini
ACCESS_TOKEN_EXPIRE_MINUTES=1440
ADMIN_ACCESS_CODE=kode_rahasia_admin_anda
ALGORITHM=HS256
```

> **Catatan XAMPP / Laragon:** Jika MySQL Anda tidak memakai password, kosongkan saja nilai `DB_PASSWORD`, menjadi:
> ```env
> DB_PASSWORD=
> ```

#### 5D. Penjelasan Setiap Variabel `.env`

| Nama Variabel | Status | Default di Kode (`config.py`) | Keterangan |
| :--- | :--- | :--- | :--- |
| `DB_USER` | Opsional | `app` | Username database MySQL Anda (umumnya `root` di laptop lokal). |
| `DB_PASSWORD` | Opsional | `app(25)!!` | Password untuk user MySQL tersebut. Kosongkan jika tanpa password. |
| `DB_HOST` | Opsional | `localhost` | Alamat host server MySQL. Gunakan `localhost` untuk lokal. |
| `DB_PORT` | Opsional | `3307` | Port MySQL. **Perhatian:** Port bawaan MySQL biasanya **`3306`**, sedangkan default di `database/config/config.py` adalah **`3307`**. Pastikan nilainya sesuai dengan port MySQL di laptop Anda! |
| `DB_NAME` | Opsional | `bai_db` | Nama database yang sudah Anda buat pada Langkah 4. |
| `SECRET_KEY` | **WAJIB** | *(tidak ada)* | Kunci rahasia untuk menandatangani & memverifikasi token JWT. Wajib diisi string acak. |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Opsional | `1440` | Lama masa berlaku token login dalam menit (`1440` menit = 24 jam). |
| `ADMIN_ACCESS_CODE` | **WAJIB** | *(tidak ada)* | Kode rahasia khusus untuk registrasi/akses dengan hak admin. Bebas tentukan untuk pengembangan lokal (misalnya `dev-admin-123`). |
| `ALGORITHM` | Opsional | `HS256` | Algoritma enkripsi yang digunakan untuk token JWT. |

> **Penting:** Jangan pernah membagikan isi file `.env` asli Anda kepada orang lain atau meng-commit-nya ke GitHub.

---

### Langkah 6: Jalankan Migrasi Database (Alembic)

Setelah MySQL berjalan dan file `.env` sudah terisi dengan benar, jalankan migrasi agar seluruh tabel database dibuat secara otomatis:

```bash
alembic upgrade head
```

Jika berhasil, Alembic akan menerapkan semua migrasi di folder `alembic/versions/` ke dalam database `bai_db`.

---

### Langkah 7: Jalankan Server FastAPI

Jalankan aplikasi menggunakan Uvicorn:

```bash
uvicorn main:app --reload
```

Opsi `--reload` membuat server otomatis me-restart setiap kali Anda mengubah kode (cocok untuk pengembangan lokal).

Jika berhasil, Anda akan melihat pesan serupa:
```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

Untuk menghentikan server, tekan `Ctrl + C` di terminal.

---

## Mengakses Dokumentasi API

Saat server sedang berjalan, buka browser dan kunjungi:

- **Swagger UI (Interaktif):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) — Anda bisa langsung mencoba (*Try it out*) semua endpoint dari browser.
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) — tampilan dokumentasi API yang rapi.
- **Dokumentasi Lengkap:** Lihat file [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) untuk rincian seluruh endpoint, parameter, format request, dan contoh response.

---

## Menjalankan Automated Tests

Untuk memastikan fitur-fitur berjalan dengan baik, jalankan pengujian menggunakan Pytest (pastikan `venv` aktif):

```bash
pytest
```

Untuk melihat output yang lebih detail per pengujian:

```bash
pytest -v
```

---

## Troubleshooting (Masalah Umum)

### 1. `ValidationError` untuk `SECRET_KEY` atau `ADMIN_ACCESS_CODE`
- **Penyebab:** File `.env` belum dibuat, lokasinya salah (tidak sejajar dengan `main.py`), atau variabel wajib `SECRET_KEY` / `ADMIN_ACCESS_CODE` belum diisi.
- **Solusi:** Periksa kembali **Langkah 5**. Pastikan nama file benar-benar `.env` (bukan `.env.txt` pada Windows).

### 2. Gagal koneksi ke MySQL (`Can't connect to MySQL server` / `Access denied`)
- **Penyebab:** Service MySQL belum berjalan, port salah, username/password salah, atau database belum dibuat.
- **Solusi:**
  1. Pastikan service MySQL aktif (**Langkah 4A**).
  2. Cek `DB_PORT` di `.env`: MySQL default biasanya berjalan di port **`3306`**, sementara default di kode adalah **`3307`**.
  3. Pastikan `DB_USER`, `DB_PASSWORD`, dan `DB_NAME` di `.env` cocok dengan konfigurasi MySQL Anda.
  4. Pastikan database `bai_db` sudah dibuat (**Langkah 4B**).

### 3. Error Execution Policy di PowerShell (Windows) saat aktivasi `venv`
- **Penyebab:** Kebijakan keamanan default Windows memblokir eksekusi skrip `.ps1`.
- **Solusi:** Jalankan `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` di PowerShell, atau gunakan **Command Prompt (CMD)** lalu jalankan `venv\Scripts\activate`.

### 4. `command not found: uvicorn` / `alembic` / `pytest`
- **Penyebab:** Virtual environment (`venv`) belum diaktifkan atau `pip install -r requirements.txt` belum dijalankan di dalam `venv`.
- **Solusi:** Aktifkan kembali `venv` (**Langkah 2**) hingga muncul tanda `(venv)` di terminal, lalu jalankan ulang perintahnya.
