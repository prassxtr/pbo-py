import sqlite3

class Database:
    def __init__(self, db_name="buku_tamu.db"):
        self.db_name = db_name
        self.buat_tabel()

    def eksekusi_query(self, query, parameter=()):
        try:
            conn = sqlite3.connect("buku_tamu.db")
            cursor = conn.cursor()
            cursor.execute(query, parameter)
            conn.commit()
            return cursor.fetchall(), None
        except sqlite3.Error as e:
            return None, str(e)
        finally:
            conn.close()

    def buat_tabel(self):
        query = """
        CREATE TABLE IF NOT EXISTS tamu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            asal TEXT NOT NULL
        )
        """
        self.eksekusi_query(query)

    def load_data(self):
        return self.eksekusi_query("SELECT * FROM tamu")
    def tambah_tamu(self, nama, asal):
        return self.eksekusi_query("INSERT INTO tamu (nama, asal) VALUES (?, ?)", (nama, asal))
    def hapus_tamu(self, id_tamu):
        return self.eksekusi_query("DELETE FROM tamu WHERE id=?", (id_tamu,))
    def update_tamu(self, id_tamu, nama, asal):
        return self.eksekusi_query("UPDATE tamu SET nama=?, asal=? WHERE id=?", (nama, asal, id_tamu))