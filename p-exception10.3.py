import json

class Pasien:
    def __init__(self, nama, umur, penyakit):
        self.nama = nama
        self.umur = umur
        self.penyakit = penyakit
        
        # Validasi manual
        if umur < 0:
            raise ValueError("Umur tidak valid!")
    
    def simpan_data(self):
        """Serialisasi objek menjadi JSON"""
        nama_file = f"pasien_{self.nama}.json"
        
        try:
            data = {
                "nama": self.nama,
                "umur": self.umur,
                "penyakit": self.penyakit
            }
            
            with open(nama_file, "w") as file:
                json.dump(data, file, indent=4)
            
            print(f"✓ Data berhasil disimpan ke: {nama_file}")
            return True
            
        except Exception as e:
            print(f"✗ Gagal menyimpan data: {e}")
            return False
    
    @classmethod
    def baca_data(cls, nama_file):
        """Deserialisasi file JSON menjadi objek"""
        try:
            with open(nama_file, "r") as file:
                data = json.load(file)
            
            # Buat objek dari data JSON
            return cls(
                nama=data["nama"],
                umur=data["umur"],
                penyakit=data["penyakit"]
            )
            
        except FileNotFoundError:
            print(f"✗ File '{nama_file}' tidak ditemukan!")
            return None
        except json.JSONDecodeError:
            print(f"✗ File '{nama_file}' bukan format JSON yang valid!")
            return None
        except KeyError as e:
            print(f"✗ Data JSON tidak lengkap. Key {e} tidak ditemukan!")
            return None

# Membuat objek dan serialisasi
print("--- Tahapan Serialisasi ---")
user1 = Pasien("atemin", 20, "pneumonia")
user1.simpan_data()

print("\n--- Tahapan Deserialisasi ---")
user_pulih = Pasien.muat_json("config_atemin.json")
if user_pulih:
    print(f"Objek dipulihkan -> tipe: {type(user_pulih)}")
    print(f"Username: {user_pulih.username}")
    print(f"Role: {user_pulih.role}")
    print(f"Is Active: {user_pulih.is_active}")
    
print("\n heandling error")
user_aman = Pasien.muat_json("config_anonim.json")