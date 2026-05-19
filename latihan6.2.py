class produk:
    def __init__(self, nama, sku, harga):
        self.nama = nama
        self.sku = sku
        self.harga = harga

    def tampilkan_info(self):
        print(f"ini adalah produk {self.nama} dengan sku {self.sku}")

class buku(produk):
    def __init__(self, nama, sku, harga, penulis):
        super().__init__(nama, sku,harga)
        self.penulis = penulis
    
    def tampilkan_info(self):
        print(f"ini adalah buku {self.nama} sku {self.sku} dengan penulis {self.penulis} dengan Harga {self.harga}")

class elektronik(produk):
    def __init__(self, nama, sku, harga, masa_garansi):
        super().__init__(nama, sku, harga)
        self.masa_garansi = masa_garansi

    def tampilkan_info(self):
        print(f"ini adalah elektronik {self.nama} masa garansi {self.masa_garansi} harga {self.harga}")
    
buku1 = buku("Laskar Pelangi", "A123", "100000", "Andrea Hirata")
buku1.tampilkan_info()

print("\n")
  
elektronik1 = elektronik("printer", "A224", "100000","2 tahun")
elektronik1.tampilkan_info()
