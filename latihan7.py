# --- Implementasi Class (Soal & Tantangan) ---

class Email:
    def kirim_pesan(self, teks_pesan):
        # Email: Tidak ada batas karakter (selalu berhasil dikirim).
        print(f"[Email] Mengirim pesan: {teks_pesan}")

class SMS:
    def kirim_pesan(self, teks_pesan):
        # SMS: Maksimal 50 karakter
        if len(teks_pesan) <= 50:
            print(f"[SMS] Mengirim pesan: {teks_pesan}")
        else:
            print("[X] Gagal kirim SMS: Pesan terlalu panjang!")

class PushNotification:
    def kirim_pesan(self, teks_pesan):
        # PushNotification: Maksimal 30 karakter
        if len(teks_pesan) <= 30:
            print(f"[Push Notif] Menampilkan layar: {teks_pesan}")
        else:
            print("[X] Gagal kirim Push Notif: Pesan terlalu panjang!")

# --- Fungsi Universal --- 

def broadcast(media_notifikasi, teks_pesan):
    media_notifikasi.kirim_pesan(teks_pesan)

# --- Contoh Penggunaan ---

# Inisialisasi objek
email1 = Email()
sms1 = SMS()
push1 = PushNotification()

pesan_pendek = "Halo, apa kabar?"
pesan_panjang = "Ini adalah pesan yang sangat panjang untuk menguji validasi karakter pada SMS dan Push Notif."

print("--- Uji Coba Pesan Pendek ---")
broadcast(email1, pesan_pendek)
broadcast(sms1, pesan_pendek)
broadcast(push1, pesan_pendek)

print("\n--- Uji Coba Pesan Panjang ---")
broadcast(email1, pesan_panjang)          # Berhasil (tanpa batas)
broadcast(sms1, pesan_panjang)            # Gagal (> 50 karakter)
broadcast(push1, pesan_panjang)           # Gagal (> 30 karakter)
