class baranggudang:
    def __init__(self, nama_barang, harga):
        self.nama_barang = nama_barang
        self.__harga_beli = 0
        self.__stok = 0

    @property
    def harga_beli(self):
        print("[Log] Mengakses data harga beli")
        return self.__harga_beli
    
    @harga_beli.setter
    def harga_beli(self, nominal_baru):
        print("[Log] Mengubah data harga beli")
        if nominal_baru > 0:
            self.__harga_beli = nominal_baru
            print("BERHASIL: Harga dapat diperbarui")
        else:
            print("GAGAL!!: Harga harus lebih besar dari 0")

    @property
    def stok(self):
        print("[Log] Mengakses data stok")
        return self.__stok
    
    @stok.setter    
    def stok(self, nominal_baru):
        print("[Log] Mengubah data stok")
        if not isinstance(nominal_baru, int):
            print("GAGAL!!: Stok harus berupa angka")
        elif nominal_baru > 0:
            self.__stok = nominal_baru
            print("BERHASIL: Stok dapat diperbarui")
        else:
            print("GAGAL!!: Stok harus lebih besar dari 0")

barang1 = baranggudang("Laptop", 1000000)
barang1.harga_beli = 100
print(f"Harga beli: {barang1.harga_beli}")
print(f"\n-----------------")
barang1.stok = "satu"
print(f"Jumlah stok: {barang1.stok}")
print(f"\n-----------------")
barang1.stok = -1000
print(f"Jumlah stok: {barang1.stok}")
print(f"\n-----------------")
barang1.stok = 1000
print(f"Jumlah stok: {barang1.stok}")