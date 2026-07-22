class pasien:
    def __init__(self, nama, no_rekam_medis, tagihan):
        self.nama= nama
        self.no_rekam_medis = no_rekam_medis
        self.__tagihan = 0
        self.tagihan = tagihan

    @property
    def tagihan(self):
        return self.__tagihan

    @tagihan.setter
    def tagihan(self, tagihan):
        if tagihan <0:
            print("tagihan tidak boleh negatiTagihan tidak boleh negatif! Nilai otomatis diatur ke 0.")
            self.__tagihan = 0
        else:
            self.__tagihan = tagihan

class pegawaiRS:
    def __init__(self, nama, id_pegawai):
        self.nama = nama
        self.id_pegawai = id_pegawai

    def bekerja(self):
        print(f"{self.nama} sedang bekerja di rumah sakit")
    
class dokter(pegawaiRS):
    def __init__(self, nama, id_pegawai, spesialis):
        super().__init__(nama, id_pegawai)
        self.spesialis = spesialis
    
    def bekerja(self):
        print(f"Dokter {self.nama},{self.spesialis} sedang memeriksa pasien")
    
class rumahsakit:
    def __init__(self,nama_rs,):
        self.nama_rs = nama_rs
        self.daftar_pasien = []

    def tambah_pasien(self, pasien):
        self.daftar_pasien. append(pasien)

    def cek_daftar_pasien(self):
        print(f"Daftar pasien di rumah sakit {self.nama_rs}")
        for pasien in self.daftar_pasien:
            print(f"- {pasien.nama} (RM: {pasien.no_rekam_medis}) | Tagihan: Rp{pasien.tagihan}")
    
class perawat:
    def bekerja(self):
        print(f"Perawat sedang bekerja di bangsal")

def mulai_shift(pekerja):
    pekerja.bekerja()

print("--- Skenario A & B: Inisialisasi RS & Validasi Setter ---")
# no A
rs_medika = rumahsakit("RS Medika husada ")
# no B
pasien1 = pasien("John Doe", "RM123", 50000)
pasien2 = pasien("koko Doe", "RM456", 75000)

pasien1.tagihan = -100000
pasien2.tagihan = 50000

print("\n--- Skenario C: Pendaftaran Pasien ke Rumah Sakit ---")
# NO C
rs_medika.tambah_pasien(pasien1)
rs_medika.tambah_pasien(pasien2)

rs_medika.cek_daftar_pasien()

print("\n--- Skenario D: Pendaftaran Pasien ke Rumah Sakit ---")
# NO D
dokter_gigi = dokter("Andi", "123", "Dokter Gigi")
perawat_gigi = perawat()

mulai_shift(dokter_gigi)
mulai_shift(perawat_gigi)