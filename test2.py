class mahasiswa:
    def __init__(self, nama, nim, ipk):
        self.nama = nama
        self.nim = nim
        self.__ipk = ipk

    @property
    def ipk(self):
        return self.__ipk

    @ipk.setter
    def ipk(self, nilaiBaru):  # Sudah diperbaiki (hanya self dan nilaiBaru)
        if 0.0 <= nilaiBaru <= 4.0:
            self.__ipk = nilaiBaru
        else:
            print("Nilai IPK tidak valid")
    
class dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn
    
    def tugas_utama(self):
        print(f"{self.nama} sedang mengajar di kelas")  # Sudah diperbaiki pake f-string

class dosenPenelitian(dosen):
    def __init__(self, nama, nidn, bidang_riset):
        super().__init__(nama, nidn)
        self.bidang_riset = bidang_riset
    
    def tugas_utama(self):
        print(f"{self.nama}, sedang mengajar dan melakukan riset di bidang {self.bidang_riset}")

class jurusan:
    def __init__(self, nama_jurusan):
        self.nama_jurusan = nama_jurusan
        self.kumpulan_mahasiswa = []

    def registrasi_mahasiswa(self, mhs):
        self.kumpulan_mahasiswa.append(mhs)

    def tampilkan_data_mahasiswa(self):
        print(f"\nDaftar mahasiswa jurusan {self.nama_jurusan}")
        for mhs in self.kumpulan_mahasiswa:
            print(f"- {mhs.nama} (NIM: {mhs.nim}) - IPK: {mhs.ipk}")

class StafAdmin:
    def tugas_utama(self):
        print("Staf Admin mengurus dokumen akademik mahasiswa.")
    
def evaluasi_kinerja(karyawan):
    karyawan.tugas_utama()

# --- Eksekusi ---
mhs1 = mahasiswa("Budi", "12345", 3.8)
mhs2 = mahasiswa("Andi", "67890", 3.5)

print("--- Skenario A: Uji Coba Setter ---")
mhs1.ipk = 4.5  # Ini akan memicu tulisan "Nilai IPK tidak valid"
print(f"IPK {mhs1.nama} sekarang: {mhs1.ipk}")  # Nilai Budi tetap 3.8 karena 4.5 ditolak

print("\n--- Skenario B: Registrasi dan Tampil Data Jurusan ---")
TI = jurusan("Teknik Informatika")
TI.registrasi_mahasiswa(mhs1)
TI.registrasi_mahasiswa(mhs2)
TI.tampilkan_data_mahasiswa()

print("\n--- Skenario C: Evaluasi Kinerja (Polimorfisme) ---")
# Menggunakan dosenPenelitian karena menginput 3 data argument
dosenmu = dosenPenelitian("Budi", "12345", "Data Mining")
adminku = StafAdmin()

evaluasi_kinerja(dosenmu)
evaluasi_kinerja(adminku)