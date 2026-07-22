class bentukGeometri:
    def hitung_luas(self):
        pass #Hanya Kerangka koaoanf, bukan implementasi

class persegi(bentukGeometri):
    def __init__(self, sisi):
        self.sisi = sisi


        #KASUS: Programer Lupa Menjalankan Override hitung_luas() disini!

kotak = persegi(5)
print(f"luas kotak: {kotak.hitung_luas()}")
#output: luas kotak none(programer jalan tanpa error, tapi SALAH!)