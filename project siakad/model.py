# model.py - Lapisan Data (Model)
# Berisi: DatabaseManager, MahasiswaModel, MataKuliahModel, KRSModel
# Menerapkan Encapsulation (atribut __db privat) dan validasi data.

import sqlite3
from datetime import datetime


class DatabaseManager:
    """Mengelola koneksi SQLite dengan prinsip Encapsulation."""
    
    def __init__(self, db_name="siakad.db"):
        self.__db_name = db_name  # Encapsulation: atribut privat
        self.__conn = None
        self.__cursor = None
        self._connect()
        self._create_tables()
    
    def _connect(self):
        """Membuka koneksi ke database."""
        try:
            self.__conn = sqlite3.connect(self.__db_name)
            self.__conn.row_factory = sqlite3.Row  # Akses kolom via nama
            self.__cursor = self.__conn.cursor()
        except sqlite3.Error as e:
            raise Exception(f"Gagal koneksi database: {e}")
    
    def _create_tables(self):
        """Membuat skema tabel jika belum ada."""
        try:
            self.__cursor.executescript("""
                CREATE TABLE IF NOT EXISTS mahasiswa (
                    nim TEXT PRIMARY KEY,
                    nama TEXT NOT NULL,
                    jurusan TEXT NOT NULL,
                    angkatan INTEGER NOT NULL
                );
                
                CREATE TABLE IF NOT EXISTS mata_kuliah (
                    kode_mk TEXT PRIMARY KEY,
                    nama_mk TEXT NOT NULL,
                    sks INTEGER NOT NULL,
                    semester INTEGER NOT NULL
                );
                
                CREATE TABLE IF NOT EXISTS krs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nim TEXT NOT NULL,
                    kode_mk TEXT NOT NULL,
                    nilai REAL,
                    tahun_ajaran TEXT NOT NULL,
                    FOREIGN KEY (nim) REFERENCES mahasiswa(nim) ON DELETE CASCADE,
                    FOREIGN KEY (kode_mk) REFERENCES mata_kuliah(kode_mk) ON DELETE CASCADE,
                    UNIQUE(nim, kode_mk, tahun_ajaran)
                );
            """)
            self.__conn.commit()
        except sqlite3.Error as e:
            raise Exception(f"Gagal membuat tabel: {e}")
    
    def execute(self, query, params=()):
        """Menjalankan query dengan auto-commit untuk operasi write."""
        try:
            self.__cursor.execute(query, params)
            self.__conn.commit()
            return self.__cursor
        except sqlite3.Error as e:
            self.__conn.rollback()
            raise Exception(f"Error SQL: {e}")
    
    def fetch_all(self, query, params=()):
        """Mengambil semua hasil query."""
        try:
            self.__cursor.execute(query, params)
            return self.__cursor.fetchall()
        except sqlite3.Error as e:
            raise Exception(f"Error fetch data: {e}")
    
    def close(self):
        """Menutup koneksi database."""
        if self.__conn:
            self.__conn.close()


# ============================================================
# MODEL SPESIFIK: Masing-masing bertanggung jawab atas satu entitas
# ============================================================

class MahasiswaModel:
    def __init__(self, db: DatabaseManager):
        self.__db = db  # Encapsulation
    
    def tambah(self, nim, nama, jurusan, angkatan):
        self._validasi(nim, nama, jurusan, angkatan)
        query = "INSERT INTO mahasiswa (nim, nama, jurusan, angkatan) VALUES (?, ?, ?, ?)"
        self.__db.execute(query, (nim.strip(), nama.strip(), jurusan.strip(), int(angkatan)))
    
    def perbarui(self, nim_lama, nim, nama, jurusan, angkatan):
        self._validasi(nim, nama, jurusan, angkatan)
        query = "UPDATE mahasiswa SET nim=?, nama=?, jurusan=?, angkatan=? WHERE nim=?"
        self.__db.execute(query, (nim.strip(), nama.strip(), jurusan.strip(), int(angkatan), nim_lama))
    
    def hapus(self, nim):
        self.__db.execute("DELETE FROM mahasiswa WHERE nim=?", (nim,))
    
    def ambil_semua(self):
        return self.__db.fetch_all("SELECT * FROM mahasiswa ORDER BY nim")
    
    def ambil_satu(self, nim):
        return self.__db.fetch_all("SELECT * FROM mahasiswa WHERE nim=?", (nim,))
    
    def _validasi(self, nim, nama, jurusan, angkatan):
        """Validasi integritas data sebelum disimpan."""
        if not nim or not nama or not jurusan:
            raise ValueError("NIM, Nama, dan Jurusan wajib diisi!")
        try:
            angk = int(angkatan)
            if angk < 2000 or angk > 2100:
                raise ValueError("Angkatan tidak valid (2000-2100)")
        except (TypeError, ValueError):
            raise ValueError("Angkatan harus berupa angka tahun yang valid!")


class MataKuliahModel:
    def __init__(self, db: DatabaseManager):
        self.__db = db
    
    def tambah(self, kode_mk, nama_mk, sks, semester):
        self._validasi(kode_mk, nama_mk, sks, semester)
        query = "INSERT INTO mata_kuliah (kode_mk, nama_mk, sks, semester) VALUES (?, ?, ?, ?)"
        self.__db.execute(query, (kode_mk.strip(), nama_mk.strip(), int(sks), int(semester)))
    
    def perbarui(self, kode_lama, kode_mk, nama_mk, sks, semester):
        self._validasi(kode_mk, nama_mk, sks, semester)
        query = "UPDATE mata_kuliah SET kode_mk=?, nama_mk=?, sks=?, semester=? WHERE kode_mk=?"
        self.__db.execute(query, (kode_mk.strip(), nama_mk.strip(), int(sks), int(semester), kode_lama))
    
    def hapus(self, kode_mk):
        self.__db.execute("DELETE FROM mata_kuliah WHERE kode_mk=?", (kode_mk,))
    
    def ambil_semua(self):
        return self.__db.fetch_all("SELECT * FROM mata_kuliah ORDER BY kode_mk")
    
    def _validasi(self, kode_mk, nama_mk, sks, semester):
        if not kode_mk or not nama_mk:
            raise ValueError("Kode MK dan Nama MK wajib diisi!")
        try:
            s, sem = int(sks), int(semester)
            if not (1 <= s <= 6):
                raise ValueError("SKS harus antara 1-6")
            if not (1 <= sem <= 8):
                raise ValueError("Semester harus antara 1-8")
        except (TypeError, ValueError):
            raise ValueError("SKS dan Semester harus angka valid!")


class KRSModel:
    def __init__(self, db: DatabaseManager):
        self.__db = db
    
    def tambah(self, nim, kode_mk, nilai, tahun_ajaran):
        self._validasi(nim, kode_mk, nilai, tahun_ajaran)
        query = """INSERT INTO krs (nim, kode_mk, nilai, tahun_ajaran) 
                   VALUES (?, ?, ?, ?)"""
        self.__db.execute(query, (nim, kode_mk, float(nilai), tahun_ajaran.strip()))
    
    def perbarui(self, id_krs, nim, kode_mk, nilai, tahun_ajaran):
        self._validasi(nim, kode_mk, nilai, tahun_ajaran)
        query = """UPDATE krs SET nim=?, kode_mk=?, nilai=?, tahun_ajaran=? 
                   WHERE id=?"""
        self.__db.execute(query, (nim, kode_mk, float(nilai), tahun_ajaran.strip(), id_krs))
    
    def hapus(self, id_krs):
        self.__db.execute("DELETE FROM krs WHERE id=?", (id_krs,))
    
    def ambil_semua(self):
        query = """SELECT k.id, m.nim, m.nama, mk.kode_mk, mk.nama_mk, 
                          k.nilai, k.tahun_ajaran
                   FROM krs k
                   JOIN mahasiswa m ON k.nim = m.nim
                   JOIN mata_kuliah mk ON k.kode_mk = mk.kode_mk
                   ORDER BY k.tahun_ajaran DESC, m.nim"""
        return self.__db.fetch_all(query)
    
    def ambil_satu(self, id_krs):
        query = "SELECT * FROM krs WHERE id=?"
        return self.__db.fetch_all(query, (id_krs,))
    
    def _validasi(self, nim, kode_mk, nilai, tahun_ajaran):
        if not nim or not kode_mk or not tahun_ajaran:
            raise ValueError("NIM, Mata Kuliah, dan Tahun Ajaran wajib diisi!")
        try:
            n = float(nilai)
            if not (0 <= n <= 100):
                raise ValueError("Nilai harus antara 0-100")
        except (TypeError, ValueError):
            raise ValueError("Nilai harus angka antara 0-100!")