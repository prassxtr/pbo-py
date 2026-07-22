# OPSI A
from abc import ABC, abstractmethod

class LayananPengiriman(ABC):
    total_transaksi = 0
    
    def __init__(self, nama_layanan):
        self.nama_layanan = nama_layanan
    
    @abstractmethod
    def hitung_ongkir(self, berat_kg, jarak_km):
        pass
    
    @classmethod
    def tambah_transaksi(cls):
        cls.total_transaksi += 1
    
    @staticmethod
    def validasi_input(angka):
        if angka <= 0:
            return False
        return True


class PengirimanReguler(LayananPengiriman):
    def hitung_ongkir(self, berat_kg, jarak_km):
        # Validasi input
        if not self.validasi_input(berat_kg) or not self.validasi_input(jarak_km):
            return "Error: Berat dan jarak harus lebih besar dari 0"
        
        ongkir = (berat_kg * 5000) + (jarak_km * 2000)
        self.tambah_transaksi()
        return ongkir


class PengirimanExpress(LayananPengiriman):
    def hitung_ongkir(self, berat_kg, jarak_km):
        # Validasi input
        if not self.validasi_input(berat_kg) or not self.validasi_input(jarak_km):
            return "Error: Berat dan jarak harus lebih besar dari 0"
        
        ongkir = (berat_kg * 10000) + (jarak_km * 3000)
        self.tambah_transaksi()
        return ongkir


print("=" * 50)
print("OPSI A: SISTEM LOGISTIK EKSPEDISI")
print("=" * 50)

# Test Pengiriman Reguler
reguler = PengirimanReguler("Reguler")
print(f"\n{reguler.nama_layanan}:")
print(f"Ongkir (5kg, 10km): Rp {reguler.hitung_ongkir(5, 10):,}")
print(f"Ongkir (10kg, 25km): Rp {reguler.hitung_ongkir(10, 25):,}")

# Test Pengiriman Express
express = PengirimanExpress("Express")
print(f"\n{express.nama_layanan}:")
print(f"Ongkir (5kg, 10km): Rp {express.hitung_ongkir(5, 10):,}")
print(f"Ongkir (10kg, 25km): Rp {express.hitung_ongkir(10, 25):,}")

# Test validasi input
print(f"\nTest Validasi Input (negatif): {reguler.hitung_ongkir(-5, 10)}")

# Test total transaksi
print(f"\nTotal Transaksi: {LayananPengiriman.total_transaksi}")

# Test abstraction (bukti error jika tidak override)
print("\n" + "=" * 50)
print("TEST ABSTRAKSI (akan error jika dipaksa instantiate):")
print("=" * 50)
try:
    abstract_test = LayananPengiriman("Test")
except TypeError as e:
    print(f"Error (seperti yang diharapkan): {e}")