class karyawan:
    def __init__(self, nama, gaji):
        self.nama = nama
        self.__gaji = gaji

    #GETTER : Mengambil data(berprilaku seperti atribut biasa)
    @property
    def gaji(self):
        print("[Log]Mengakses data gaji")
        return self.__gaji

    #SETTER : Mengubah data
    @gaji.setter
    def gaji(self, nominal_baru):
        print("[Log]Mengubah data gaji")
        if nominal_baru < 3000000:
            print("GAGAL!!: Gaji anda lebih kecil dari UMR (Rp. 3.000.000)")
        else:
            self.__gaji = nominal_baru
            print("BERHASIL: Gaji dapat diperbarui")

staff1 = karyawan("Budi", 5000000)
staff1.gaji = 2700000
staff1.gaji = 3000000
print(staff1.gaji)