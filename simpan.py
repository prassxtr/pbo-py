class pesanan:
    def __init__(self, nama_pelanggan):
        nama_pelanggan = nama_pelanggan 
        
def hapus_pesanan(self, menu, harga):
        if menu in self.menu_dipesan:
            self.menu_dipesan.remove(menu) # Menghapus dari list
            self.total_harga -= harga     # Mengurangi total harga
            print(f"Berhasil menghapus {menu}")
        else:
            print(f"{menu} tidak ditemukan di pesanan!")



def tampilkan_info(self):
            print(f"\n--- Struk {self.nama_pelanggan} ---")
            print(f"Menu: {', '.join(self.menu_dipesan)}")
            print(f"Total Bayar: Rp{self.total_harga}")

pesanan1 = pesanan("John Doe")