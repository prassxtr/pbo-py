class Email:
    def kirim_pesan(self, teks_pesan):
        print(f"[Email] Mengirim pesan: {teks_pesan}")

class SMS:
    def kirim_pesan(self, teks_pesan):
        print(f"[SMS] Mengirim pesan: {teks_pesan}")

class PushNotification:
    def kirim_pesan(self, teks_pesan):
        print(f"[Push Notif] Menampilkan layar: {teks_pesan}")

# 2. Fungsi Universal di luar class
def broadcast(media_notifikasi, teks_pesan):
    media_notifikasi.kirim_pesan(teks_pesan)

# --- Contoh Cara Menjalankannya ---

# Inisialisasi Objek
email1 = Email()
sms1 = SMS()
push1 = PushNotification()

# Memanggil fungsi broadcast
broadcast(email1, "Halo Dunia!")
broadcast(sms1, "Halo Dunia!")
broadcast(push1, "Halo Dunia!")
