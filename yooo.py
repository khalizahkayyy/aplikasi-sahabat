import streamlit as st
import json
import os
import random

FILE = "sahabat_gui.json"

DATA_AWAL = [
    {
        "nama": "Alika/pika",
        "makanan": "makan semuanya",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
    {
        "nama": "Nazifa/sipa",
        "makanan": "Mie ayam",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
    {
        "nama": "Sofiya",
        "makanan": "mie ayam",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
    {
        "nama": "Ghina",
        "makanan": "Semua makanan yg paling fav",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
    {
        "nama": "Queen",
        "makanan": "makan semuanya yang dia suka",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
    {
        "nama": "Cynara/nara",
        "makanan": "makan semuanya",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
    {
        "nama": "Aqila/qila",
        "makanan": "makan semuanya",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
    {
        "nama": "Maulida",
        "makanan": "makan semuanya",
        "kenangan": "",
        "pesan": "",
        "wishlist": ""
    },
]

def muat():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            isi = json.load(f)
            if isi:
                return isi
    return DATA_AWAL

def simpan(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

if "data" not in st.session_state:
    st.session_state.data = muat()

data = st.session_state.data

st.markdown("""
<style>
.stApp {
    background-color: #FFF0F5;
}
h1 {
    color: #D63384;
    text-align: center;
}
.bunga {
    text-align: center;
    font-size: 22px;
    color: #FF69B4;
    letter-spacing: 8px;
}
</style>
""", unsafe_allow_html=True)

bunga = ""
for i in range(20):
    bunga = bunga + random.choice(["✿", "❀", "✽"])

st.markdown(
    f'<div class="bunga">{bunga}</div>',
    unsafe_allow_html=True
)

st.title("Aplikasi Sahabat")

st.markdown(
    f'<div class="bunga">{bunga}</div>',
    unsafe_allow_html=True
)

with st.form("tambah_sahabat", clear_on_submit=True):
    nama = st.text_input(
        "Nama Sahabat:"
    )
    makanan = st.text_input(
        "Makanan Favorit:"
    )
    kenangan = st.text_input(
        "Kenangan Seru:"
    )
    pesan = st.text_input(
        "Pesan Buat Dia:"
    )
    wishlist = st.text_input(
        "Wishlist Dia:"
    )
    tombol_tambah = st.form_submit_button(
        "Tambah Sahabat"
    )

if tombol_tambah:
    if not nama.strip():
        st.warning(
            "Nama sahabatnya isi dulu dong"
        )
    else:
        data.append({
            "nama": nama.strip(),
            "makanan": makanan.strip(),
            "kenangan": kenangan.strip(),
            "pesan": pesan.strip(),
            "wishlist": wishlist.strip()
        })
        simpan(data)
        st.success(
            f"{nama.strip()} udah ditambahin!"
        )

st.write("**Daftar Sahabatku:**")

for s in data:
    st.write(
        f"{s['nama']} - suka {s['makanan']}"
    )

if data:
    pilihan = st.selectbox(
        "Klik nama sahabatnya:",
        range(len(data)),
        format_func=lambda i: f"{data[i]['nama']} - suka {data[i]['makanan']}"
    )

    if st.button("Lihat Kenangan"):
        s = data[pilihan]
        st.info(
            f"Nama: {s['nama']}\n\n"
            f"Makanan favorit: {s['makanan']}\n\n"
            f"Kenangan: {s['kenangan']}\n\n"
            f"Pesan: {s.get('pesan', '')}\n\n"
            f"Wishlist Dia: {s.get('wishlist', '')}"
        )

    if st.button("Hapus"):
        nama_hapus = data[pilihan]["nama"]
        del data[pilihan]
        simpan(data)
        st.success(
            f"{nama_hapus} dihapus dari daftar"
        )
        st.rerun()
else:
    st.write("Belum ada sahabat di daftar")