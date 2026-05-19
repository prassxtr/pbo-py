
#  INI MERUPAKAN CLASS INDUK (PARENT CLASS/SUPER CLASS)
class pegawai:
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji
    def absensi(self):
        print(f"{self.nama} telah melakukan  absensi")

    def bekerja(self):
        print(f"{self.nama} sedang bekerja")

# INI ADALAH CLASS ANAK (CHILD CLASS/SUB CLASS)
class satpam(pegawai):
    pass

class dosen(pegawai):
    def __init__(self, nama, gaji, nidn):
        super().__init__(nama, gaji)
        self.nidn = nidn

    def bekerja(self):
        print(f"Dosen {self.nama} sedang mengajar")
        
        

# MEMBUAT OBJEK BARU
satpam1 = satpam("siri", 500000)
dosen1 = dosen("baby", 1000000, 12344)
satpam1.absensi()
satpam1.bekerja()

dosen1.absensi()
dosen1.bekerja()