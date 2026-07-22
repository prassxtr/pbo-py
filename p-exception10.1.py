class kalkulator:
    @staticmethod
    def proses_pembagian(data_atas, data_bawah):
        print(f"\n [proses] menghitung {data_atas} / {data_bawah}")
        
        try:
            # Catatan: Secara matematika pembagian dengan negatif itu valid. 
            # Namun, jika ini memang aturan validasi Anda, kode ini dipertahankan.
            if data_bawah < 0: 
                raise ValueError("pembagian dengan bilangan negatif tidak diizinkan")
            
            # Perbaikan 1: Menggunakan '=' dan masuk ke dalam blok try
            hasil = data_atas / data_bawah 
            
        # Perbaikan 2: Indentasi yang benar dan huruf kapital yang tepat
        except ZeroDivisionError:
            print(" [error] Terjadi ZeroDivisionError, tidak bisa membagi dengan 0")
        except TypeError:
            print(f" [error] Terjadi TypeError, tidak bisa membagi dengan string data salah")
        except ValueError as pesan_error:
            print(f" [error] Validasi ditolak: {pesan_error}")
        except Exception as e:
            print(f" [error] Terjadi kesalahan sistem: {e}")
            
        # Perbaikan 3: Blok 'else' hanya ada satu, dan diletakkan setelah semua 'except'
        else:
            print(f" [success] Hasil perhitungan = {hasil}")
            
        # Perbaikan 4: Typo pada string '[sistem]'
        finally:
            print(f" [sistem] Membersihkan memori kalkulasi")

# --- Contoh Pengujian ---
kalkulator.proses_pembagian(63, 11)   # Sukses
kalkulator.proses_pembagian(10, 0)   # ZeroDivisionError
kalkulator.proses_pembagian(10, -5)  # ValueError (karena logika < 0)
kalkulator.proses_pembagian(10, "lima") # TypeError
