import sqlite3

class InventarisModel:
    def __init__(self, db_name="gudang.db"):
        self.db_name = db_name
        self.buat_tabel()

    def eksekusi_query(self, query, parameter=()):
        """Helper method untuk mengeksekusi query SQL"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute(query, parameter)
            conn.commit()
            return cursor.fetchall(), None
        except sqlite3.Error as e:
            return None, str(e)
        finally:
            conn.close()

    def buat_tabel(self):
        """Membuat tabel barang jika belum ada"""
        query = """
        CREATE TABLE IF NOT EXISTS barang (
            kode_barang TEXT PRIMARY KEY,
            nama_barang TEXT NOT NULL,
            kategori TEXT NOT NULL,
            harga INTEGER NOT NULL
        )
        """
        self.eksekusi_query(query)

    def get_semua_barang(self):
        """Mengambil semua data barang"""
        return self.eksekusi_query("SELECT * FROM barang")

    def tambah_barang(self, kode, nama, kategori, harga):
        """Menambahkan barang baru"""
        return self.eksekusi_query(
            "INSERT INTO barang (kode_barang, nama_barang, kategori, harga) VALUES (?, ?, ?, ?)",
            (kode, nama, kategori, harga)
        )

    def update_barang(self, kode, nama, kategori, harga):
        """Mengupdate data barang berdasarkan kode"""
        return self.eksekusi_query(
            "UPDATE barang SET nama_barang=?, kategori=?, harga=? WHERE kode_barang=?",
            (nama, kategori, harga, kode)
        )

    def hapus_barang(self, kode):
        """Menghapus barang berdasarkan kode"""
        return self.eksekusi_query(
            "DELETE FROM barang WHERE kode_barang=?",
            (kode,)
        )