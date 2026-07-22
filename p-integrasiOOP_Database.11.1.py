# CLASS ENTITAS
class karyawan:
    def __init__(self, nama,jabatan, gaji):
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

# CLASS DAO
class karyawanDAO:
    def __init__(self, koneksi_db):
        self.conn = koneksi_db

    def simpan(self, objek_karyawan):
        query = "INSERT INTO karyawan (nama, jabatan, gaji) VALUES (?,?,?)"
        cursor = self.conn.cursor()
        cursor.execute(query, (objek_karyawan.nama, objek_karyawan.jabatan, objek_karyawan.gaji))
        self.conn.commit()