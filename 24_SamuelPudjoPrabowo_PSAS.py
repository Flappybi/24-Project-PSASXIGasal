import tkinter as tk
from tkinter import ttk


data_keuangan = []


def show_frame(frame):
    frame.tkraise()

def login():
    if ent_email.get() == "pudjosamuel12@gmail.com" and ent_password.get() == "12345":
        show_frame(hal_menu)
    else:
        lbl_login_status.config(text="Email atau password salah!", fg="red")

def tambah_data():
    
    tanggal = ent_tanggal.get()
    sumber = ent_sumber.get()
    jumlah = float(ent_jumlah.get())
    kategori = combo_kategori.get()
    status = var_status.get()
    frekuensi = int(ent_frekuensi.get())
    keterangan = ent_keterangan.get()

    if tanggal and sumber and kategori and keterangan:
        data_keuangan.append({
            "Tanggal": tanggal,
            "Sumber": sumber,
            "Jumlah": jumlah,
            "Kategori": kategori,
            "Status": status,
            "Frekuensi": frekuensi,
            "Keterangan": keterangan
            })
        clear_form()
        lbl_status_data.config(text="✅ Data berhasil ditambahkan!", fg="green")
    else:
        lbl_status_data.config(text="Isi semua kolom wajib!", fg="red")
  

def clear_form():
    ent_tanggal.delete(0, tk.END)
    ent_sumber.delete(0, tk.END)
    ent_jumlah.delete(0, tk.END)
    ent_frekuensi.delete(0, tk.END)
    ent_keterangan.delete(0, tk.END)
    combo_kategori.set("")
    var_status.set("Belum")

def tampilkan_data():
    
    for i in tabel_tampil.get_children():
        tabel_tampil.delete(i)
    for d in data_keuangan:
        tabel_tampil.insert("", "end", values=(
            d["Tanggal"], d["Sumber"], d["Jumlah"], d["Kategori"], d["Status"], d["Frekuensi"], d["Keterangan"]
        ))

def cari_data():
    keyword = ent_cari.get().lower()
    for i in tabel_cari.get_children():
        tabel_cari.delete(i)
    for d in data_keuangan:
        if keyword in d["Sumber"].lower() or keyword in d["Keterangan"].lower():
            tabel_cari.insert("", "end", values=(
                d["Tanggal"], d["Sumber"], d["Jumlah"], d["Kategori"], d["Status"], d["Frekuensi"], d["Keterangan"]
            ))

def hitung_total():

    total = sum(d["Jumlah"] for d in data_keuangan)
    lbl_total.config(text=f"💰 Total Pemasukan: Rp {total:,.2f}")

    for i in tabel_laporan.get_children():
        tabel_laporan.delete(i)
    for d in data_keuangan:
        tabel_laporan.insert("", "end", values=(
            d["Tanggal"], d["Sumber"], d["Jumlah"], d["Kategori"], d["Status"], d["Frekuensi"], d["Keterangan"]
        ))


root = tk.Tk()
root.title("Aplikasi Keuangan Pribadi")
root.geometry("850x500")

root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)


hal_login = tk.Frame(root)
hal_menu = tk.Frame(root)
hal_tambah = tk.Frame(root)
hal_tampil = tk.Frame(root)
hal_cari = tk.Frame(root)
hal_laporan = tk.Frame(root)

for frame in (hal_login, hal_menu, hal_tambah, hal_tampil, hal_cari, hal_laporan):
    frame.grid(row=0, column=0, sticky="nsew")


tk.Label(hal_login, text="LOGIN KEUANGAN PRIBADI", font=("Arial", 18, "bold")).pack(pady=40)
tk.Label(hal_login, text="Email:").pack()
ent_email = tk.Entry(hal_login, width=30)
ent_email.pack()
tk.Label(hal_login, text="Password:").pack()
ent_password = tk.Entry(hal_login, show="*", width=30)
ent_password.pack()
lbl_login_status = tk.Label(hal_login, text="")
lbl_login_status.pack(pady=5)
tk.Button(hal_login, text="Login", width=20, command=login).pack(pady=10)


tk.Label(hal_menu, text="MENU UTAMA", font=("Arial", 18, "bold")).pack(pady=30)
tk.Button(hal_menu, text="Tambah Data", width=20, command=lambda: show_frame(hal_tambah)).pack(pady=5)
tk.Button(hal_menu, text="Tampil Data", width=20, command=lambda: [tampilkan_data(), show_frame(hal_tampil)]).pack(pady=5)
tk.Button(hal_menu, text="Cari Data", width=20, command=lambda: show_frame(hal_cari)).pack(pady=5)
tk.Button(hal_menu, text="Laporan Total", width=20, command=lambda: [hitung_total(), show_frame(hal_laporan)]).pack(pady=5)
tk.Button(hal_menu, text="Logout", width=20, command=lambda: show_frame(hal_login)).pack(pady=20)

frm_input = tk.Frame(hal_tambah)
frm_input.pack(pady=20)

tk.Label(frm_input, text="Tanggal (DD-MM-YYYY):").grid(row=0, column=0, sticky="w", padx=10, pady=5)
ent_tanggal = tk.Entry(frm_input)
ent_tanggal.grid(row=0, column=1)

tk.Label(frm_input, text="Sumber Pemasukan:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
ent_sumber = tk.Entry(frm_input)
ent_sumber.grid(row=1, column=1)

tk.Label(frm_input, text="Jumlah (Rp):").grid(row=2, column=0, sticky="w", padx=10, pady=5)
ent_jumlah = tk.Entry(frm_input)
ent_jumlah.grid(row=2, column=1)

tk.Label(frm_input, text="Kategori:").grid(row=3, column=0, sticky="w", padx=10, pady=5)
combo_kategori = ttk.Combobox(frm_input, values=["Rutin", "Tidak Rutin"])
combo_kategori.grid(row=3, column=1)

tk.Label(frm_input, text="Status Ditabung:").grid(row=4, column=0, sticky="w", padx=10, pady=5)
var_status = tk.StringVar(value="Belum")
tk.Radiobutton(frm_input, text="Sudah", variable=var_status, value="Sudah").grid(row=4, column=1, sticky="w")
tk.Radiobutton(frm_input, text="Belum", variable=var_status, value="Belum").grid(row=4, column=2, sticky="w")

tk.Label(frm_input, text="Frekuensi Transaksi (Integer):").grid(row=5, column=0, sticky="w", padx=10, pady=5)
ent_frekuensi = tk.Entry(frm_input)
ent_frekuensi.grid(row=5, column=1)

tk.Label(frm_input, text="Keterangan:").grid(row=6, column=0, sticky="w", padx=10, pady=5)
ent_keterangan = tk.Entry(frm_input)
ent_keterangan.grid(row=6, column=1)

lbl_status_data = tk.Label(hal_tambah, text="")
lbl_status_data.pack(pady=5)
tk.Button(frm_input, text="Simpan Data", command=tambah_data).grid(row=7, column=0, columnspan=2, pady=10)
tk.Button(hal_tambah, text="⬅ Kembali ke Menu", command=lambda: show_frame(hal_menu)).pack(pady=5)


tabel_tampil = ttk.Treeview(hal_tampil, columns=("Tanggal","Sumber","Jumlah","Kategori","Status","Frekuensi","Keterangan"), show="headings")
for col in tabel_tampil["columns"]:
    tabel_tampil.heading(col, text=col)
tabel_tampil.pack(expand=True, fill="both", padx=20, pady=20)
tk.Button(hal_tampil, text="⬅ Kembali ke Menu", command=lambda: show_frame(hal_menu)).pack(pady=5)


tk.Label(hal_cari, text="Cari Pemasukan", font=("Arial", 14, "bold")).pack(pady=10)
ent_cari = tk.Entry(hal_cari, width=40)
ent_cari.pack(pady=5)
tk.Button(hal_cari, text="Cari", command=cari_data).pack(pady=5)
tabel_cari = ttk.Treeview(hal_cari, columns=("Tanggal","Sumber","Jumlah","Kategori","Status","Frekuensi","Keterangan"), show="headings")
for col in tabel_cari["columns"]:
    tabel_cari.heading(col, text=col)
tabel_cari.pack(expand=True, fill="both", padx=20, pady=10)
tk.Button(hal_cari, text="⬅ Kembali ke Menu", command=lambda: show_frame(hal_menu)).pack(pady=5)


tk.Label(hal_laporan, text="Laporan Total Pemasukan", font=("Arial", 14, "bold")).pack(pady=10)
lbl_total = tk.Label(hal_laporan, text="Total: Rp 0", font=("Arial", 12))
lbl_total.pack(pady=5)
tabel_laporan = ttk.Treeview(hal_laporan, columns=("Tanggal","Sumber","Jumlah","Kategori","Status","Frekuensi","Keterangan"), show="headings")
for col in tabel_laporan["columns"]:
    tabel_laporan.heading(col, text=col)
tabel_laporan.pack(expand=True, fill="both", padx=20, pady=10)
tk.Button(hal_laporan, text="⬅ Kembali ke Menu", command=lambda: show_frame(hal_menu)).pack(pady=5)


show_frame(hal_login)
root.mainloop()
