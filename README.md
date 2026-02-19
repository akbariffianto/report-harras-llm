# 🛡️ Harassment Response Analysis API

Aplikasi ini adalah API berbasis **FastAPI** yang menganalisis kasus pelecehan menggunakan **Retrieval-Augmented Generation (RAG)** dan **Google Gemini AI**. Sistem ini menyediakan analisis hukum, dasar hukum yang relevan, dan rencana tindakan untuk setiap laporan pelecehan.

---

## 📋 Daftar Isi
- [Fitur Utama](#fitur-utama)
- [Persyaratan Sistem](#persyaratan-sistem)
- [Instalasi & Setup](#instalasi--setup)
- [Konfigurasi](#konfigurasi)
- [Menjalankan Aplikasi](#menjalankan-aplikasi)
- [Menggunakan API](#menggunakan-api)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Fitur Utama

✅ Analisis otomatis kasus pelecehan menggunakan AI  
✅ Pencarian referensi hukum dari database vektor (ChromaDB)  
✅ Integrasi Google Gemini 2.5 Flash sebagai LLM  
✅ Penyimpanan riwayat laporan di database  
✅ API RESTful dengan dokumentasi interaktif (Swagger UI)  
✅ Support untuk berbagai tipe lokasi dan pelaku pelecehan  

---

## 📦 Persyaratan Sistem

Pastikan Anda memiliki:

- **Python 3.11 atau lebih baru**
- **pip** (Python package manager)
- **Git** (untuk clone repository)
- **Internet connection** (untuk API Google Generative AI)
- **Google API Key** (gratis dari Google Cloud Console)

### Cek Versi Python:
```bash
python --version
```

---

## 🚀 Instalasi & Setup

### 1️⃣ Clone atau Download Repository

Jika repository di GitHub:
```bash
git clone https://github.com/username/hackathon-trial.git
cd hackathon-trial
```

Atau jika file sudah ada di komputer:
```bash
cd C:\hackathon\trial
```

### 2️⃣ Buat Virtual Environment

**Di Windows (PowerShell):**
```powershell
python -m venv hackathon_trial
.\hackathon_trial\Scripts\Activate.ps1
```

**Di Windows (CMD):**
```cmd
python -m venv hackathon_trial
hackathon_trial\Scripts\activate.bat
```

**Di macOS/Linux:**
```bash
python3 -m venv hackathon_trial
source hackathon_trial/bin/activate
```

Setelah berhasil, prompt akan menampilkan `(hackathon_trial)` di awal.

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Tunggu sampai semua package selesai terinstall (5-10 menit tergantung koneksi).

**Jika ada error**, coba:
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

---

## ⚙️ Konfigurasi

### 1️⃣ Dapatkan Google API Key

1. Buka https://aistudio.google.com/apikey
2. Klik **"Create API Key"** atau **"Create new API Key in Google Cloud Console"**
3. Copy API Key yang sudah dibuat
4. Pastikan **Gemini API** sudah diaktifkan

### 2️⃣ Setup File `.env`

Buat atau edit file `.env` di folder project:

```bash
# Windows PowerShell
notepad .env
```

Isi dengan konfigurasi berikut:

```env
# Google Generative AI
GOOGLE_API_KEY=paste_your_api_key_here

# Database Configuration
DB_USER=anything_but_revisi
DB_PASS==EEnP8ky8RR-JXA9#d35[78juU2th@XH
DB_HOST=103.185.52.138
DB_PORT=1185
DB_NAME=anything_but_revisi
```

**⚠️ PENTING:**
- Ganti `paste_your_api_key_here` dengan API Key Anda (jangan gunakan kutip)
- **Jangan upload `.env` ke GitHub** karena berisi API Key yang sensitif
- File `.env` sudah ada di `.gitignore` ✓

### 3️⃣ Verifikasi Setup

```bash
python -c "import google.generativeai; print('✓ Google AI Library OK')"
python -c "import chromadb; print('✓ ChromaDB OK')"
python -c "import fastapi; print('✓ FastAPI OK')"
```

---

## ▶️ Menjalankan Aplikasi

### 1️⃣ Pastikan Virtual Environment Aktif

**Windows:**
```powershell
.\hackathon_trial\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
source hackathon_trial/bin/activate
```

### 2️⃣ Jalankan Aplikasi

```bash
python main.py
```

Atau dengan uvicorn langsung:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3️⃣ Tunggu hingga Muncul Pesan

```
🚀 Memulai Inisialisasi Sistem AI...
INFO:     Uvicorn running on http://127.0.0.1:8000
```

Jika muncul pesan di atas, aplikasi berhasil berjalan!

---

## 🌐 Menggunakan API

### Akses Dokumentasi Interaktif

Buka browser dan kunjungi:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoint Utama

#### POST `/api/analisis`

Mengirim laporan pelecehan untuk dianalisis.

**Request Body:**
```json
{
  "lokasi": "kantor",
  "jenis_tindakan": "pelecehan seksual verbal",
  "pelaku": "atasan",
  "bukti": "message chat dan email",
  "kronologi": "Kejadian terjadi pada Jumat, 15 Februari 2026 pukul 14:30 di ruang meeting lantai 5. Atasan saya membuat komentar yang tidak pantas tentang penampilan fisik dengan nada yang menggoda.",
  "tujuan": "lapor"
}
```

**Response (Contoh):**
```json
{
  "apakah_pelecehan": true,
  "dasar_hukum": [
    "UU No. 6 Tahun 2024 tentang Penghapusan Kekerasan dalam Ruang Domestik",
    "UU No. 11 Tahun 2008 tentang Informasi dan Transaksi Elektronik"
  ],
  "analisis_ai": "Berdasarkan kronologi yang dijelaskan, tindakan atasan Anda memenuhi kriteria pelecehan seksual...",
  "rencana_tindakan": [
    "Dokumentasi pesan/bukti lebih lanjut",
    "Lapor ke HR Department",
    "Pertimbangkan mediasi atau legal action"
  ],
  "draft_laporan": "Laporan Pelecehan Seksual di Tempat Kerja..."
}
```

### Contoh Menggunakan cURL

```bash
curl -X POST "http://localhost:8000/api/analisis" \
  -H "Content-Type: application/json" \
  -d '{
    "lokasi": "kantor",
    "jenis_tindakan": "pelecehan verbal",
    "pelaku": "rekan_kerja",
    "kronologi": "Rekan kerja saya membuat komentar yang menyindir tentang pekerjaan saya",
    "tujuan": "lapor"
  }'
```

### Contoh Menggunakan Python

```python
import requests
import json

url = "http://localhost:8000/api/analisis"
data = {
    "lokasi": "kantor",
    "jenis_tindakan": "pelecehan verbal",
    "pelaku": "rekan_kerja",
    "kronologi": "Rekan kerja saya membuat komentar yang menyindir",
    "tujuan": "lapor"
}

response = requests.post(url, json=data)
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
```

---

## 🔧 Troubleshooting

### ❌ Error: "GOOGLE_API_KEY tidak ditemukan"

**Solusi:**
1. Pastikan file `.env` ada di folder project
2. Restart aplikasi setelah membuat/edit `.env`
3. Cek apakah ada spasi sebelum/sesudah API Key

### ❌ Error: "ModuleNotFoundError: No module named 'fastapi'"

**Solusi:**
```bash
pip install -r requirements.txt
```

### ❌ Error: "Cannot connect to database"

**Solusi:**
1. Cek koneksi internet
2. Pastikan kredensial DB di `.env` benar
3. Cek apakah server database aktif

### ❌ Error: "Port 8000 already in use"

**Solusi 1** - Gunakan port lain:
```bash
uvicorn main:app --reload --port 8001
```

**Solusi 2** - Kill process yang menggunakan port 8000:

Windows:
```powershell
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

macOS/Linux:
```bash
lsof -i :8000
kill -9 <PID>
```

### ❌ Error: "Virtual environment tidak aktif"

Pastikan Anda sudah menjalankan:

**Windows:**
```powershell
.\hackathon_trial\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
source hackathon_trial/bin/activate
```

---

## 📁 Struktur Folder

```
hackathon-trial/
├── main.py              # FastAPI server utama
├── models.py            # SQLAlchemy database models
├── database.py          # Database configuration
├── ingest.py            # Script untuk ingest data ke ChromaDB
├── requirements.txt     # Daftar dependencies Python
├── .env                 # Environment variables (JANGAN commit!)
├── .gitignore           # Files yang diabaikan Git
├── data.txt             # Data hukum/referensi
├── chroma_db/           # ChromaDB database folder
└── README.md            # File ini
```

---

## 🤝 Kontribusi

Jika Anda ingin berkontribusi:

1. Fork repository
2. Buat branch baru: `git checkout -b feature/nama-fitur`
3. Commit perubahan: `git commit -m "Deskripsi perubahan"`
4. Push ke branch: `git push origin feature/nama-fitur`
5. Buat Pull Request

---

## 📄 Lisensi

Project ini menggunakan lisensi MIT. Silakan gunakan secara bebas dengan mencantumkan nama penulis.

---

## 📞 Kontak & Support

Jika ada pertanyaan atau issue:
- Buat issue di GitHub
- Hubungi tim developer
- Check dokumentasi di `/docs`

---

**✨ Happy Coding! ✨**
