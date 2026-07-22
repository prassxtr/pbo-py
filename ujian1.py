class Pasien:
    def __init__(self, nama, no_rekam_medis, tagihan):
        self.nama = nama
        self.no_rekam_medis = no_rekam_medis
        self.__tagihan = tagihan
        
    @property
    def tagihan(self):
        return self.__tagihan
    
    @tagihan.setter
    def tagihan(self, tagihan):
        if tagihan < 0:
            print("Tagihan tidak boleh negatif! Nilai otomatis diatur ke 0.")
            self.__tagihan = 0
        else:
            self.__tagihan = tagihan

class pegawaiRs:
    def __init__(self, nama, id_pegawai):
        self.nama = nama
        self.id_pegawai = id_pegawai

    def bekerja(self):
        print(f"{self.nama} sedang bekerja di rumah sakit")

class dokter(pegawaiRs):
    def __init__(self, nama, id_pegawai, spesialis):
        super().__init__(nama, id_pegawai)
        self.spesialis = spesialis
    
    def bekerja(self):
        print(f"dokter {self.nama}, spesialis {self.spesialis} sedang memeriksa pasien")

class rumahSakit:
    def __init__(self, nama_rs):
        self.nama_rs = nama_rs
        self.daftar_pasien = []

    def tambah_pasien(self, pasien):
        self.daftar_pasien.append(pasien)
    
    def cek_daftar_pasien(self):
        print(f"Daftar pasien di rumah sakit {self.nama_rs}")
        # Cukup satu perulangan ini saja, yang duplikat di bawahnya sudah dihapus
        for pasien in self.daftar_pasien:
            print(f"- {pasien.nama} (RM: {pasien.no_rekam_medis}) | Tagihan: Rp{pasien.tagihan}")

class perawat:
    def bekerja(self):
        print(f"Perawat sedang bekerja di bangsal")

def mulai_shift(pegawai):
    pegawai.bekerja()

# --- Eksekusi Skenario ---
rsMedika = rumahSakit("RS Medika Husada")

pasien1 = Pasien("AMING HUYY", "RM0013", 50000)
pasien2 = Pasien("KOKO DOYOK", "RM0014", 75000)

print("--- Uji Coba Setter ---")
pasien1.tagihan = -100000  # Memicu validasi negatif
pasien2.tagihan = 50000

rsMedika.tambah_pasien(pasien1)
rsMedika.tambah_pasien(pasien2)

print("\n--- Cetak Daftar Pasien ---")
rsMedika.cek_daftar_pasien()

print("\n--- Shift Kerja (Polimorfisme) ---")
dokterGigi = dokter("Andi", "123", "Dokter Gigi")
perawatGigi = perawat()

mulai_shift(dokterGigi)
mulai_shift(perawatGigi)