import tkinter as tk
class FormSiakad:
    def __init__ (self,root):
        # 1.konfigurasi window utama
        self.root = root
        self.root.title('Form Siakad')
        self.root.geometry('400x300') # lebar x tinggi
        # menambahkan padding pada window
        self.root.config(padx=20, pady=20)

        # baris 0: judul
        self.label_judul = tk.Label(self.root, text='Form Registrasi Mahasiswa Baru', font=('Verdana', 14,'bold',))
        self.label_judul.grid(row=0, column=0, columnspan=2 , pady=(0,15))

        self.label_Nim = tk.Label(self.root, text='Nim:', font=('Verdana', 14,'bold'))
        self.label_Nim.grid(row=1, column=0, pady=5, sticky='w')

        self.label_namaLengkap = tk.Label(self.root, text='Nama Lengkap:', font=('Verdana', 14,'bold'))
        self.label_namaLengkap.grid(row=2, column=0, pady=5, sticky='w')

        self.label_ProgramStudi = tk.Label(self.root, text='Program Studi:', font=('Verdana', 14,'bold'))
        self.label_ProgramStudi.grid(row=3, column=0, pady=5, sticky='w')

        self.label_TahunAnkatan = tk.Label(self.root, text='Tahun Ankatan:', font=('Verdana', 14,'bold'))
        self.label_TahunAnkatan.grid(row=4, column=0, pady=5, sticky='w')

        self.label_Alamat = tk.Label(self.root, text='Alamat:', font=('Verdana', 14,'bold'))
        self.label_Alamat.grid(row=5, column=0, pady=5, sticky='w')

        self.btn_simpan =tk.Button(self.root, text='SImpan', bg='green' , fg='white')
        # arah mata angin di tkinter: w=west/kiri 

        self.entry_Nim = tk.Entry(self.root, width=35)
        self.entry_Nim.grid(row=1, column=1, pady=5, sticky='w')
        self.entry_namaLengkap = tk.Entry(self.root, width=35)
        self.entry_namaLengkap.grid(row=2, column=1, pady=5, sticky='w')
        self.entry_ProgramStudi = tk.Entry(self.root, width=35)
        self.entry_ProgramStudi.grid(row=3, column=1, pady=5, sticky='w')
        self.entry_TahunAngkatan = tk.Entry(self.root, width=35)
        self.entry_TahunAngkatan.grid(row=4, column=1, pady=5, sticky='w')
        self.entry_Alamat = tk.Entry(self.root, width=35)
        self.entry_Alamat.grid(row=5, column=1, pady=5, sticky='w')

        self.btn_simpan.grid(row=6, column=0, columnspan=2, pady=15, sticky='we') # sticky='we' agar button menempel ke kiri dan kanan window



# eksekusi aplikasisederhana
# Membuat objek window utama
jendela = tk.Tk() #tk.Tk() adalah fungsi untuk membuat window canvas dasar
# Membuat objek aplikasi

app = FormSiakad(jendela)
jendela.mainloop() # harus selalu di akhir program agar window tetap tampil