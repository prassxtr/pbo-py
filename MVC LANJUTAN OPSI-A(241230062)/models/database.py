import sqlite3

class MahasiswaModel:
    def __init__(self, db_name="kampus.db"):
        self.db_name = db_name
        self.buat_tabel()

    def eksekusi_query(self, query, parameter=()):
        """Method untuk mengeksekusi query SQL"""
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
        """Membuat tabel mahasiswa jika belum ada"""
        query = """
        CREATE TABLE IF NOT EXISTS mahasiswa (
            nim TEXT PRIMARY KEY,
            nama TEXT NOT NULL,
            jurusan TEXT NOT NULL,
            tahun INTEGER NOT NULL
        )
        """
        self.eksekusi_query(query)

    def get_semua_mhs(self):
        """Mengambil semua data mahasiswa"""
        return self.eksekusi_query("SELECT * FROM mahasiswa")

    def tambah_mhs(self, nim, nama, jurusan, tahun):
        """Menambahkan mahasiswa baru"""
        return self.eksekusi_query(
            "INSERT INTO mahasiswa (nim, nama, jurusan, tahun) VALUES (?, ?, ?, ?)",
            (nim, nama, jurusan, tahun)
        )

    def update_mhs(self, nim, nama, jurusan, tahun):
        """Mengupdate data mahasiswa"""
        return self.eksekusi_query(
            "UPDATE mahasiswa SET nama=?, jurusan=?, tahun=? WHERE nim=?",
            (nama, jurusan, tahun, nim)
        )

    def hapus_mhs(self, nim):
        """Menghapus mahasiswa"""
        return self.eksekusi_query(
            "DELETE FROM mahasiswa WHERE nim=?",
            (nim,)
        )