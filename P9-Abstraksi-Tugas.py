from abc import ABC, abstractmethod

class PegawaiPerusahaan(ABC):
    total_transaksi = 0
    
    def __init__(self, nama, nip):
        self.nama = nama
        self.nip = nip
    
    @abstractmethod
    def hitung_pajak(self, gaji_pokok):
        pass
    
    @classmethod
    def tambah_transaksi(cls):
        cls.total_transaksi += 1
    
    @staticmethod
    def validasi_input(angka):
        if angka <= 0:
            return False
        return True


class PegawaiTetap(PegawaiPerusahaan):
    def hitung_pajak(self, gaji_pokok):
        # Validasi input
        if not self.validasi_input(gaji_pokok):
            return "Error: Gaji pokok harus lebih besar dari 0"
        
        pajak = gaji_pokok * 0.10  # 10%
        self.tambah_transaksi()
        return pajak


class PegawaiFreelance(PegawaiPerusahaan):
    def hitung_pajak(self, gaji_pokok):
        # Validasi input
        if not self.validasi_input(gaji_pokok):
            return "Error: Gaji pokok harus lebih besar dari 0"
        
        pajak = gaji_pokok * 0.05  # 5%
        self.tambah_transaksi()
        return pajak


# ==================== TESTING OPSI B ====================
print("=" * 50)
print("OPSI B: SISTEM PERHITUNGAN PAJAK KARYAWAN")
print("=" * 50)

# Test Pegawai Tetap
pegawai_tetap = PegawaiTetap("Budi Santoso", "PT001")
print(f"\n{pegawai_tetap.nama} ({pegawai_tetap.nip}) - Pegawai Tetap:")
print(f"Gaji Pokok: Rp 8.000.000")
print(f"Pajak (10%): Rp {pegawai_tetap.hitung_pajak(8000000):,}")
print(f"Gaji Pokok: Rp 12.000.000")
print(f"Pajak (10%): Rp {pegawai_tetap.hitung_pajak(12000000):,}")

# Test Pegawai Freelance
pegawai_freelance = PegawaiFreelance("Siti Aminah", "FL001")
print(f"\n{pegawai_freelance.nama} ({pegawai_freelance.nip}) - Pegawai Freelance:")
print(f"Gaji Pokok: Rp 5.000.000")
print(f"Pajak (5%): Rp {pegawai_freelance.hitung_pajak(5000000):,}")
print(f"Gaji Pokok: Rp 7.500.000")
print(f"Pajak (5%): Rp {pegawai_freelance.hitung_pajak(7500000):,}")

# Test validasi input
print(f"\nTest Validasi Input (negatif): {pegawai_tetap.hitung_pajak(-5000000)}")

# Test total transaksi
print(f"\nTotal Transaksi: {PegawaiPerusahaan.total_transaksi}")

# Test abstraction (bukti error jika tidak override)
print("\n" + "=" * 50)
print("TEST ABSTRAKSI (akan error jika dipaksa instantiate):")
print("=" * 50)
try:
    abstract_test = PegawaiPerusahaan("Test", "000")
except TypeError as e:
    print(f"Error (seperti yang diharapkan): {e}") 