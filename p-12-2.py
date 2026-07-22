import tkinter as tk
class FormData:
    def __init__ (self,root):
        # 1.konfigurasi window utama
        self.root = root
        self.root.title('Formulir Pendataan')
        self.root.geometry('400x300') # lebar x tinggi
        # menambahkan padding pada window
        self.root.config(padx=20, pady=20)

        # baris 0: judul
        self.label_judul = tk.Label(self.root, text='Form Input Data Pegawai', font=('Arial', 14,'bold'))
        self.label_judul.grid(row=0, column=0, columnspan=2 , pady=(0,15))

        self.label_nik = tk.Label(self.root, text='NIK:', font=('Arial', 14,'bold'))
        self.label_nik.grid(row=1, column=0, pady=5, sticky='w')

        self.label_nama = tk.Label(self.root, text='Nama:', font=('Arial', 14,'bold'))
        self.label_nama.grid(row=2, column=0, pady=5, sticky='w')

        self.btn_simpan =tk.Button(self.root, text='SImpan', bg='green' , fg='white')
        # arah mata angin di tkinter: w=west/kiri 

        self.entry_nik = tk.Entry(self.root, width=25)
        self.entry_nik.grid(row=1, column=1, pady=5, sticky='w')
        self.entry_nama = tk.Entry(self.root, width=25)
        self.entry_nama.grid(row=2, column=1, pady=5, sticky='w')

        self.btn_simpan.grid(row=3, column=0, columnspan=2, pady=15, sticky='we') # sticky='we' agar button menempel ke kiri dan kanan window



# eksekusi aplikasisederhana
# Membuat objek window utama
jendela = tk.Tk() #tk.Tk() adalah fungsi untuk membuat window canvas dasar
# Membuat objek aplikasi

app = FormData(jendela)
jendela.mainloop() # harus selalu di akhir program agar window tetap tampil