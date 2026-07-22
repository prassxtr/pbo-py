import sqlite3

class ModelProduk:
    def __init__(self, db_name="gudang.db"):
        self.db_name = db_name
        self.buat_tabel() # Membuat Tabel otomatis saat class dipanggil

    def _koneksi(self):
        # Fungsi internal (protected)
        return sqlite3.connect(self.db_name)

    def buat_tabel(self):
        query = """
        CREATE TABLE IF NOT EXISTS produk(
            kode_produk TEXT PRIMARY KEY,
            nama_produk TEXT NOT NULL,
            kategori TEXT NOT NULL,
            stok INTEGER NOT NULL
        )
        """
        try:
            connect = self._koneksi()
            cursor = connect.cursor()
            cursor.execute(query)
            connect.commit()
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal membuat tabel: {e}")
        finally:
            connect.close()

    # Menambah data (CREATE)
    def tambah_produk(self, kode, nama, kategori, stok):
        query = "INSERT INTO produk (kode_produk, nama_produk, kategori, stok) VALUES (?, ?, ?, ?)"
        try:
            connect = self._koneksi()
            cursor = connect.cursor()
            
            # Validasi tipe data awal untuk stok
            if not isinstance(stok, int) or stok < 0:
                raise ValueError("Stok awal harus berupa angka bulat dan tidak boleh negatif!")
                
            cursor.execute(query, (kode, nama, kategori, stok))
            connect.commit()
            print(f"[SUKSES] Produk '{nama}' berhasil ditambahkan.")
        except ValueError as e:
            print(f"[DITOLAK] {e}")
        except sqlite3.IntegrityError:
            print(f"[DITOLAK] Kode produk '{kode}' sudah terdaftar (Primary Key Duplikat).")
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal menambah data: {e}")
        finally:
            connect.close()

    # Membaca data (READ)
    def tampilkan_semua(self):
        query = "SELECT * FROM produk"
        try:
            connect = self._koneksi()
            cursor = connect.cursor()
            cursor.execute(query)
            hasil = cursor.fetchall()
            
            print("\n--- Daftar Inventaris Produk ---")
            if not hasil:
                print("Database gudang masih kosong.")
            else:
                for baris in hasil:
                    print(f"Kode: {baris[0]} | Nama: {baris[1]} | Kategori: {baris[2]} | Stok: {baris[3]} pcs")
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal menampilkan data: {e}")
        finally:
            connect.close()

    # Mengubah data (UPDATE) dengan Custom Error Validation
    def update_stok(self, kode, stok_baru):
        query = "UPDATE produk SET stok = ? WHERE kode_produk = ?"
        try:
            # 1. Validasi integritas data sebelum dieksekusi ke database
            if not isinstance(stok_baru, int):
                raise TypeError("Stok harus berupa angka bulat!")
            if stok_baru < 0:
                raise ValueError("Stok tidak boleh negatif!") # Custom Error sesuai perintah soal
                
            connect = self._koneksi()
            cursor = connect.cursor()
            
            # Cek apakah produknya ada atau tidak
            cursor.execute("SELECT * FROM produk WHERE kode_produk = ?", (kode,))
            if cursor.fetchone() is None:
                print(f"[GAGAL] Produk dengan kode '{kode}' tidak ditemukan.")
                return

            # Eksekusi update jika validasi lolos
            cursor.execute(query, (stok_baru, kode))
            connect.commit()
            print(f"[SUKSES] Stok untuk kode '{kode}' berhasil diubah menjadi {stok_baru}.")
            
        except (TypeError, ValueError) as e:
            print(f"[DITOLAK] Gagal Update: {e}") # Menangkap error dan menggagalkan update
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal mengubah data: {e}")
        finally:
            # Pastikan koneksi ditutup jika connect sempat dibuat
            if 'connect' in locals():
                connect.close()

    # Menghapus data (DELETE)
    def hapus_produk(self, kode):
        query = "DELETE FROM produk WHERE kode_produk = ?"
        try:
            connect = self._koneksi()
            cursor = connect.cursor()
            
            # Cek apakah produknya ada atau tidak sebelum dihapus
            cursor.execute("SELECT * FROM produk WHERE kode_produk = ?", (kode,))
            if cursor.fetchone() is None:
                print(f"[GAGAL] Produk dengan kode '{kode}' tidak ditemukan.")
                return

            cursor.execute(query, (kode,))
            connect.commit()
            print(f"[SUKSES] Produk dengan kode '{kode}' berhasil dihapus.")
        except sqlite3.Error as e:
            print(f"[ERROR DB] Gagal menghapus data: {e}")
        finally:
            connect.close()


# --- Demo Eksekusi Program ---
if __name__ == "__main__":
    # Inisialisasi Model
    db_gudang = ModelProduk()

    print("-- UJI COBA CREATE --")
    db_gudang.tambah_produk("ABC001", "MACBOOK", "Elektronik", 12)
    db_gudang.tambah_produk("ABC002", "GOOGLE PIXEL", "Elektronik", 9)
    db_gudang.tambah_produk("ABC003", "SONY TV", "ELECTRONIK", 19)

    # Tampilkan Data Awal
    db_gudang.tampilkan_semua()

    print("\n-- UJI COBA UPDATE --")
    db_gudang.update_stok("ABC004", 15)

    print("\n-- UJI COBA UPDATE --")
    # Ini akan memicu raise ValueError("Stok tidak boleh negatif!") sesuai perintah soal
    db_gudang.update_stok("ABC002", -5) 

    print("\n-- UJI COBA DELETE --")
    db_gudang.hapus_produk("ABC003")

    # Tampilkan Hasil Akhir setelah Update dan Delete
    db_gudang.tampilkan_semua()