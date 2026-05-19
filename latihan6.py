class kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def tampilkan_info(self):
        print(f"ini adalah kendaraan {self.merk} tahun {self.tahun}")

class mobil(kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu
    
    def tampilkan_info(self):
        print(f"ini adalah mobil {self.merk} tahun {self.tahun} dengan {self.jumlah_pintu} pintu")

class motor(kendaraan):
    def __init__(self, merk, tahun,):
        super().__init__(merk, tahun)
        self.jenis_transmisi = ['matic', 'manual']