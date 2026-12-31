import tkinter as tk
from tkinter import messagebox
import json
import os
import random

FILE = "sahabat_gui.json"

def muat():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def simpan(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

data = muat()

jendela = tk.Tk()
jendela.title("Aplikasi Sahabat")
jendela.geometry("420x760")
jendela.configure(bg="#FFF0F5")

for i in range(40):
    bunga = tk.Label(
        jendela,
        text=random.choice(["✿", "❀", "✽"]),
        font=("Arial", random.randint(10, 18)),
        bg="#FFF0F5",
        fg=random.choice(["#FFB6C1", "#FF69B4", "#FFC0CB"])
    )
    bunga.place(x=random.randint(0, 400), y=random.randint(0, 740))

judul = tk.Label(
    jendela,
    text="Aplikasi Sahabat",
    font=("Arial", 18, "bold"),
    bg="#FFF0F5",
    fg="#D63384"
)
judul.pack(pady=15)

tk.Label(jendela, text="Nama Sahabat:", bg="#FFF0F5", font=("Arial", 11)).pack()
input_nama = tk.Entry(jendela, width=35, font=("Arial", 11))
input_nama.pack(pady=5)

tk.Label(jendela, text="Makanan Favorit:", bg="#FFF0F5", font=("Arial", 11)).pack()
input_makanan = tk.Entry(jendela, width=35, font=("Arial", 11))
input_makanan.pack(pady=5)

tk.Label(jendela, text="Kenangan Seru:", bg="#FFF0F5", font=("Arial", 11)).pack()
input_kenangan = tk.Entry(jendela, width=35, font=("Arial", 11))
input_kenangan.pack(pady=5)

tk.Label(jendela, text="Pesan Buat Dia:", bg="#FFF0F5", font=("Arial", 11)).pack()
input_pesan = tk.Entry(jendela, width=35, font=("Arial", 11))
input_pesan.pack(pady=5)

tk.Label(jendela, text="Wishlist Bareng Dia:", bg="#FFF0F5", font=("Arial", 11)).pack()
input_wishlist = tk.Entry(jendela, width=35, font=("Arial", 11))
input_wishlist.pack(pady=5)

tk.Label(jendela, text="Daftar Sahabatku:", bg="#FFF0F5", font=("Arial", 11, "bold")).pack(pady=10)

daftar = tk.Listbox(jendela, width=45, height=8, font=("Arial", 10))
daftar.pack(pady=5)

def refresh():
    daftar.delete(0, tk.END)
    for s in data:
        daftar.insert(tk.END, f"{s['nama']} - suka {s['makanan']}")

def tambah():
    nama = input_nama.get().strip()
    makanan = input_makanan.get().strip()
    kenangan = input_kenangan.get().strip()
    pesan = input_pesan.get().strip()
    wishlist = input_wishlist.get().strip()

    if not nama:
        messagebox.showwarning("Eh", "Nama sahabatnya isi dulu dong")
        return

    data.append({
        "nama": nama,
        "makanan": makanan,
        "kenangan": kenangan,
        "pesan": pesan,
        "wishlist": wishlist
    })
    simpan(data)
    refresh()

    input_nama.delete(0, tk.END)
    input_makanan.delete(0, tk.END)
    input_kenangan.delete(0, tk.END)
    input_pesan.delete(0, tk.END)
    input_wishlist.delete(0, tk.END)

    messagebox.showinfo("Berhasil", f"{nama} udah ditambahin!")

def isi_wishlist():
    pilihan = daftar.curselection()
    if not pilihan:
        messagebox.showwarning("Eh", "Klik dulu nama bestie-mu")
        return

    wishlist = input_wishlist.get().strip()
    if not wishlist:
        messagebox.showwarning("Eh", "Wishlist-nya tulis dulu dong")
        return

    s = data[pilihan[0]]
    s["wishlist"] = wishlist
    simpan(data)

    input_wishlist.delete(0, tk.END)
    messagebox.showinfo("Berhasil", f"Wishlist {s['nama']} udah kesimpen!")

def lihat_detail():
    pilihan = daftar.curselection()
    if not pilihan:
        messagebox.showwarning("Eh", "Klik dulu nama sahabatnya")
        return

    s = data[pilihan[0]]
    messagebox.showinfo(
        s["nama"],
        f"Nama: {s['nama']}\n"
        f"Makanan favorit: {s['makanan']}\n"
        f"Kenangan: {s['kenangan']}\n"
        f"Pesan: {s.get('pesan', '')}\n"
        f"Wishlist: {s.get('wishlist', '')}"
    )

def hapus():
    pilihan = daftar.curselection()
    if not pilihan:
        messagebox.showwarning("Eh", "Klik dulu yang mau dihapus")
        return

    nama = data[pilihan[0]]["nama"]
    del data[pilihan[0]]
    simpan(data)
    refresh()
    messagebox.showinfo("Dihapus", f"{nama} dihapus dari daftar")

tk.Button(
    jendela, text="Tambah Sahabat",
    command=tambah, bg="#FF69B4", fg="white",
    font=("Arial", 11, "bold"), width=25
).pack(pady=5)

tk.Button(
    jendela, text="Isi Wishlist",
    command=isi_wishlist, bg="#BA55D3", fg="white",
    font=("Arial", 11, "bold"), width=25
).pack(pady=5)

tk.Button(
    jendela, text="Lihat Kenangan",
    command=lihat_detail, bg="#87CEEB", fg="white",
    font=("Arial", 11, "bold"), width=25
).pack(pady=5)

tk.Button(
    jendela, text="Hapus",
    command=hapus, bg="#FF6B6B", fg="white",
    font=("Arial", 11, "bold"), width=25
).pack(pady=5)

refresh()
jendela.mainloop()