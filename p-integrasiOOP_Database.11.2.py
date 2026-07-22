import sqlite3

class KaryawanModel:
    def __init__(self, db_name="perusahaan.db"):
        self.db_name = db_name
        self.buat_tabel() # Membuat Tabel otomatis saat class dipanggil

    def _koneksi(self):
        #fungsi internal (protect)
        return sqlite3.connect(self.db_name)
    
    #buat tabel
    def buat_tabel (self):
        query= """
        create table if not exists karyawan(
            id integer primary key autoincrement,
            nama text not null,
            jabatan text not null,
            gaji real not null

        )
        """

        #Exceptiom Hndling
        try:
            connect = self._koneksi()
            cursor = connect.cursor()
            cursor.execute(query)
            connect.commit()
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal membuat tabel")
        finally:
            connect.close()
    #menambah data (create)
    def tambah_karyawan(self, nama, jabatan, gaji):
        query = "Insert into karyawan (nama, jabatan, gaji) values (?,?,?)" #tanda tanya untuk mencegah SQL injection
         #Exceptiom Hndling
        try:
            connect = self._koneksi()
            cursor = connect.cursor()
            #validasi tipe data
            if not isinstance(gaji, (int, float)): 
                raise TypeError("Gaji harus berupa angka Numerik!")
            
            #mengeksekusi query dengan parameter '?' untuk keamanan
            cursor.execute(query, (nama, jabatan, gaji))
            connect.commit()
            print(f"[SUKSES] Karyawan '{nama} berhasil ditmbahkan'")
        except TypeError as e:
            print(f"[DITOLAK] {e}")
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal membuat tabel: {e}")
        finally:
            connect.close()

    #membaca data (READ)
    def tampilkan_semua(self):
        query = "select * from karyawan"
        try:
            connect = self._koneksi()
            cursor = connect.cursor()
            cursor.execute(query)
            hasil = cursor.fetchall()
            connect.commit()
            print("\n --- Daftar Karyawan ---")
            if not hasil:
                print("Database masih kosong")
            else:
                for baris in hasil:
                    print(f"ID: {baris[0]} | Nama: {baris[1]} | Posisi: {baris[2]} | Gaji: Rp {baris[3]:,.0f}")
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal membuat tabel: {e}")
        finally:
            connect.close()

#Eksekusi
#instalisasi Model (Otomatis membuat file perusahaan.db dan tabelnya)
db = KaryawanModel()
# Tambah data
db.tambah_karyawan("Budi Santoso", "Manager", 15000000)
db.tambah_karyawan("Siti Aminah", "Staff IT", 8000000)
db.tambah_karyawan("Andi Pratama", "Admin", 6000000)

db.tampilkan_semua()