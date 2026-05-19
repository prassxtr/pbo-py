# KOMPOSISI

class mesin:
    def __init__(self, kapasitas):
        self.kapasitas = kapasitas
    def nyalakan(self):
        print(f"Mesin menyala dengan kapasitas {self.kapasitas} cc menyala :VROOMMM!!!!")

class Mobil:
    def __init__(self,merk, kapasitas_mesin):
        self.merk = merk
        self.mesin = mesin(kapasitas_mesin)
    def Starter(self):
        print(f"Mobil {self.merk} menyala")
        self.mesin.nyalakan()
    
    def __del__(self):
        print(f"\nMobil {self.merk} telah di hapus dari memori.")

mobil1 = Mobil("Toyota", 2000)
mobil1.Starter()
mobil2 = Mobil("Honda", 1500)
mobil2.Starter()