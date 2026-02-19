from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

# Inisialisasi Base untuk pendefinisian model tabel
Base = declarative_base()

class RiwayatLaporan(Base):
    """Model untuk menyimpan riwayat laporan pelecehan dan analisis AI"""
    __tablename__ = "riwayat_laporan"

    # Identitas Unik
    id = Column(Integer, primary_key=True, index=True)
    
    # Detail Kejadian
    lokasi = Column(String, nullable=False)
    pelaku = Column(String, nullable=False)
    kronologi = Column(Text, nullable=False)
    
    # Output Analisis dari Sistem AI
    hasil_analisis = Column(Text, nullable=False)

    def __repr__(self):
        return f"<RiwayatLaporan(id={self.id}, lokasi='{self.lokasi}', pelaku='{self.pelaku}')>"