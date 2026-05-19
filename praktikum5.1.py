# CONTOH BENTUK ASOSIASI

class Dokter:
    def __init__(self, nama, spesialis):
        self.nama = nama
        self.spesialis = spesialis

    def  periksa_pasien(self, pasien): 
        print(f"dr.{self.nama} merupakan {self.spesialis} sedang melayani pasien {pasien}")


class Pasien:
    def __init__(self, nama):
        self.nama = nama

    def konsultasi(self, objek_dokter):
        print(f"\n Pasien {self.nama} datang keruangan Dr.{objek_dokter.nama}")
        # pasien memanggil method milik dokter, lalu mengirimkan ke dirinya sendiri
        objek_dokter.periksa_pasien(self.nama)


dr_andi = Dokter("Andi", "Dokter Umum")
pasien_budi = Pasien("Budi")

pasien_budi.konsultasi(dr_andi) 
    