import os
from langchain_community.document_loaders import TextLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Konfigurasi Path
FILE_PATH = "data.txt"
CHROMA_PATH = "chroma_db/"

def buat_database_vektor():
    """Membaca dokumen teks dan menyimpannya ke dalam database vektor ChromaDB"""
    
    # 1. Loading Dokumen
    print(f"📚 Membaca dokumen: {FILE_PATH}...")
    try:
        loader = TextLoader(FILE_PATH, encoding='utf-8')
        dokumen = loader.load()
    except FileNotFoundError:
        print(f"❌ Error: File '{FILE_PATH}' tidak ditemukan.")
        return

    # 2. Text Splitting
    # Memecah teks menjadi potongan kecil agar pencarian lebih akurat
    print("✂️  Memecah teks menjadi potongan kecil (chunks)...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len
    )
    chunks = text_splitter.split_documents(dokumen)
    print(f"✅ Berhasil memecah menjadi {len(chunks)} potongan teks.")

    # 3. Embedding Generation
    # Menggunakan model open-source untuk mengubah teks menjadi angka (vektor)
    print("🧠 Memproses vektor dengan model all-MiniLM-L6-v2...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 4. Storage
    # Menyimpan hasil embedding ke database vektor lokal
    print("💾 Menyimpan data ke ChromaDB...")
    Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings, 
        persist_directory=CHROMA_PATH
    )
    
    print(f"🎉 SUKSES! Database vektor siap digunakan di folder: {CHROMA_PATH}")

if __name__ == "__main__":
    buat_database_vektor()