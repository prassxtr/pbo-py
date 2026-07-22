# 1. import modeul abc
from abc import ABC, abstractmethod

# 2. buat class abstrak wajib mewarisi ABC
class bentukGeometri(ABC):
    @abstractmethod
    def hitung_luas(self):
        pass #Hanya Kerangka koaoanf, bukan implementasi

class persegi(bentukGeometri):
    def __init__(self, sisi):
        self.sisi = sisi
        
    #jika method ini di hapus, program akan error
    def hitung_luas(self):
        return self.sisi * self.sisi
    
class lingkaran(bentukGeometri):
    def __init__(self, radius):
        self.radius = radius
        
    #jika method ini di hapus, program akan error
    def hitung_luas(self):
        return 3.14 * self.radius * self.radius
        
# ----- EKSEKUSI KODE -----
#percobaan 2: instansiasi anak yang patuh kontrak
kotak = persegi(5)
lingkaran = lingkaran(10)
print(f"luas kotak: {kotak.hitung_luas()}")
print(f"luas lingkaran: {lingkaran.hitung_luas()}")   