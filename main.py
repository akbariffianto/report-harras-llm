import os
from enum import Enum
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Konfigurasi LangChain & AI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI

# Integrasi Database Lokal
from database import SessionLocal
from models import RiwayatLaporan

# --- CONFIGURATION ---
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY tidak ditemukan. Pastikan file .env sudah dikonfigurasi.")

# --- INITIALIZE RAG & LLM ---
print("🚀 Memulai Inisialisasi Sistem AI...")
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

# Menggunakan model Gemini 2.5 Flash terbaru
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3
)

# --- FASTAPI SETUP ---
app = FastAPI(
    title="Harassment Response API", 
    description="API untuk analisis kasus pelecehan menggunakan RAG dan Gemini AI",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- SCHEMAS (OpenSpec) ---
class LokasiEnum(str, Enum):
    kantor = "kantor"
    kampus = "kampus"
    online = "online"
    ruang_publik = "ruang_publik"

class PelakuEnum(str, Enum):
    atasan = "atasan"
    dosen = "dosen"
    rekan_kerja = "rekan_kerja"
    orang_asing = "orang_asing"
    keluarga = "keluarga"

class LaporanRequest(BaseModel):
    lokasi: LokasiEnum
    jenis_tindakan: str
    pelaku: PelakuEnum
    bukti: Optional[str] = None
    kronologi: str
    tujuan: str = "lapor"

class AnalisisResponse(BaseModel):
    apakah_pelecehan: bool
    dasar_hukum: List[str]
    analisis_ai: str
    rencana_tindakan: List[str]
    draft_laporan: Optional[str]

# --- DEPENDENCY ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- ENDPOINTS ---
@app.post("/api/analisis", response_model=AnalisisResponse)
async def analisis_kasus(laporan: LaporanRequest, db: SessionLocal = Depends(get_db)):
    """Endpoint utama untuk menganalisis kasus berdasarkan referensi hukum."""
    try:
        # 1. Retrieval: Cari konteks hukum dari database vektor
        kueri = f"{laporan.lokasi} {laporan.jenis_tindakan} {laporan.kronologi}"
        docs = retriever.invoke(kueri)
        konteks_hukum = "\n\n".join([doc.page_content for doc in docs])
        
        # 2. Reasoning: Analisis menggunakan Gemini AI
        prompt = f"""
        Anda adalah asisten hukum dan psikologis yang berempati. 
        Gunakan referensi aturan hukum berikut untuk menganalisis kasus:
        
        REFERENSI HUKUM:
        {konteks_hukum}
        
        KASUS:
        Lokasi: {laporan.lokasi.value}, Pelaku: {laporan.pelaku.value}, Tindakan: {laporan.jenis_tindakan}
        Kronologi: "{laporan.kronologi}"
        
        TUGAS:
        Tulis analisis dalam 2 paragraf:
        1. Validasi perasaan korban & analisis berdasarkan hukum di atas.
        2. Strategi aman dan langkah hukum praktis.
        Gunakan Bahasa Indonesia yang tenang dan profesional.
        """
        
        response = llm.invoke(prompt)
        analisis_teks = response.content

        # 3. Persistence: Simpan ke PostgreSQL
        db.add(RiwayatLaporan(
            lokasi=laporan.lokasi.value,
            pelaku=laporan.pelaku.value,
            kronologi=laporan.kronologi,
            hasil_analisis=analisis_teks
        ))
        db.commit()

        return AnalisisResponse(
            apakah_pelecehan=True,
            dasar_hukum=["Referensial Dokumen Hukum Internal (RAG)"],
            analisis_ai=analisis_teks,
            rencana_tindakan=["Amankan bukti", "Hubungi Satgas/HRD", "Cari dukungan psikologis"],
            draft_laporan=f"Yth. Pihak Berwenang, Saya melaporkan kejadian {laporan.jenis_tindakan}..."
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Server is running"}