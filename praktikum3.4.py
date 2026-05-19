class PesananCaffe:
    def __init__(self, nama_pelanggan):
        # Menggunakan snake_case (huruf kecil) agar konsisten dan aman dari error
        self.nama_pelanggan = nama_pelanggan
        self.menu_dipesan = []
        self.total_harga = 0
    
    def tambah_pesanan(self, menu, harga):
        # 1. Masukkan nama menu ke dalam list
        self.menu_dipesan.append(menu)
        
        # 2. Tambahkan harga ke total_harga
        self.total_harga += harga
        print(f"[+] '{menu}' berhasil ditambahkan ke pesanan {self.nama_pelanggan} (Rp{harga})")

    def hapus_pesanan(self, menu, harga):
        if menu in self.menu_dipesan:
            self.menu_dipesan.remove(menu)
            self.total_harga -= harga
            print(f"[-] '{menu}' berhasil dihapus dari pesanan {self.nama_pelanggan} (Rp{harga})")
        else:
            print(f"[!] '{menu}' tidak ditemukan di pesanan {self.nama_pelanggan}")

    def cetak_struk(self):
            print(f"\n--- Struk: {self.nama_pelanggan} ---")
            print("Menu Dipesan :")
            
            # Menggunakan perulangan untuk mencetak tiap item di dalam list
            for menu in self.menu_dipesan:
                print(f"- {menu}")
                
            print(f"Total Harga  : Rp{self.total_harga}")

#  PENGGUNAAN
pelanggan1 = PesananCaffe("Arma")

# Menambah pesanan pertama
print("--- Menambah pesanan ---")
pelanggan1.tambah_pesanan("Espresso", 15000)
pelanggan1.tambah_pesanan("Croissant", 25000)

# pelanggan1.cetak_struk()
# Menghapus pesanan
print("\n--- Menghapus pesanan ---")
pelanggan1.hapus_pesanan("Espresso", 15000)

# Cek hasil akhir
pelanggan1.cetak_struk()