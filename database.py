import os
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Memuat konfigurasi dari file .env
load_dotenv()

try:
    from models import Base
except ImportError:
    print("⚠️ WARNING: File 'models.py' tidak ditemukan di direktori.")
    Base = None

# Konfigurasi Database dari Environment Variables
DB_USER = os.getenv("DB_USER")
DB_PASS_RAW = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# URL Encoding untuk password yang mengandung karakter spesial (seperti '@')
DB_PASS_ENCODED = quote_plus(DB_PASS_RAW) if DB_PASS_RAW else ""
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS_ENCODED}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Inisialisasi Engine dan Session SQLAlchemy
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Menyiapkan skema database di server"""
    if not all([DB_USER, DB_PASS_RAW, DB_HOST]):
        print("❌ Error: Variabel environment database (DB_USER, DB_PASS, DB_HOST) belum diatur.")
        return
        
    if Base is None:
        print("❌ Gagal inisialisasi: Definisi tabel di models.py tidak ditemukan.")
        return

    try:
        with engine.begin() as conn:
            print(f"🏗️  Menyambungkan ke database di {DB_HOST}...")
            # Membuat tabel jika belum ada berdasarkan class di models.py
            Base.metadata.create_all(bind=engine)
            print("✅ SUKSES! Sinkronisasi tabel berhasil dilakukan.")
    except Exception as e:
        print(f"❌ TERJADI ERROR SAAT INIT DB: {e}")

if __name__ == "__main__":
    init_db()