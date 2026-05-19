# Membuat class buku
class buku:
    # Membuat attribut
    nama_perpustakaan = "Perpustakaan Universitas Muhammadiyah Pontianak"

# Membuat Constructor  buku
    def __init__(self, judul, penulis, tahun_terbit):
        self.judul = judul
        self.penulis = penulis
        self.tahun_terbit = tahun_terbit
        self.status_pinjam = False

# Membuat method pinjam_buku
    def pinjam_buku(self):
        if self.status_pinjam == False:
            self.status_pinjam = True
            print(f"Buku '{self.judul}' Buku berhasil dipinjam.")
        else:
            print(f"Maaf, Buku '{self.judul}' sedang di pinjam orang lain.")

# Membuat  objek buku
buku1 = buku("Pemrograman Python Komplet", "Jubilee Enterprise", 2024)
buku2 = buku("Belajar Pemrograman Web untuk Pemula", "Kristianto Haryodi", 2024)
buku3 = buku("Bumi Manusia", "Pramoedya", 2010)

# Simulasi peminjaman buku
print("Percobaan peminjaman pertama:")
buku1.pinjam_buku()

print("\nPercobaan peminjaman kedua:")
buku2.pinjam_buku()

print("\nPercobaan peminjaman ketiga:")
buku2.pinjam_buku()