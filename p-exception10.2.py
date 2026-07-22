import json

class Pasien:
    def __init__(self, nama, umur, penyakit):
        self.nama = nama
        self.umur = umur
        self.penyakit = penyakit
        
        # ✅ Validasi: umur tidak boleh negatif
        if umur < 0:
            raise ValueError("Umur tidak valid!")

    def simpan_data(self):
        """Menyimpan data pasien ke JSON"""
        nama_file = f"pasien_{self.nama}.json"
        
        try:
            data = {
                "nama": self.nama,
                "umur": self.umur,
                "penyakit": self.penyakit
            }
            
            with open(nama_file, "w") as file:
                json.dump(data, file, indent=4)
            
            print(f"[SUKSES] Data pasien {self.nama} berhasil disimpan")
            
        except Exception as e:
            print(f"[ERROR] Gagal menyimpan: {e}")
    
    @classmethod
    def baca_data(cls, nama_file):
        """Membaca data pasien dari JSON"""
        try:
            with open(nama_file, "r") as file:
                data = json.load(file)
            
            return cls(
                nama=data["nama"],
                umur=data["umur"],
                penyakit=data["penyakit"]
            )
            
        except FileNotFoundError:
            print(f"[ERROR] File '{nama_file}' tidak ditemukan!")
            return None

# ==========================================
# TESTING
# ==========================================

print("\n Membuat pasien dengan data valid...")
pasien1 = Pasien("Budi", 35, "Demam Berdarah")
pasien1.simpan_data()

print("\n Membuat pasien dengan umur -5 (invalid)...")
try:
    pasien_invalid = Pasien("Ani", -5, "Flu")  # ✅ Gunakan class, bukan instance
except ValueError as e:
    print(f"[ERROR] {e}")
    print("Program berhasil menangani error dan tidak crash!")

print("\nMembaca kembali data yang disimpan...")
pasien_dibaca = Pasien.baca_data("pasien_Budi.json")
if pasien_dibaca:
    print(f"Nama: {pasien_dibaca.nama}")
    print(f"Umur: {pasien_dibaca.umur}")
    print(f"Penyakit: {pasien_dibaca.penyakit}")