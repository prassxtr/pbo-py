class Buku:
    # Class Attribute
    nama_perpustakaan = "Perpustakaan Universitas Muhammadiyah Pontianak"

    # Constructor
    def __init__(self, judul, penulis, tahun_terbit):
        self.judul = judul
        self.penulis = penulis
        self.tahun_terbit = tahun_terbit
        self.status_dipinjam = False  # default saat dibuat

    # Method untuk meminjam buku
    def pinjam_buku(self):
        if self.status_dipinjam == False:
            self.status_dipinjam = True
            print(f"Buku '{self.judul}' berhasil dipinjam.")
        else:
            print(f"Maaf, buku '{self.judul}' sedang dipinjam orang lain.")


# Membuat minimal 2 objek buku
buku1 = Buku("Laskar Pelangi", "Andrea Hirata", 2005)
buku2 = Buku("Bumi Manusia", "Pramoedya Ananta Toer", 1980)

# Simulasi peminjaman buku1 dua kali
print("Percobaan peminjaman pertama:")
buku1.pinjam_buku()

print("\nPercobaan peminjaman kedua:")
buku1.pinjam_buku()