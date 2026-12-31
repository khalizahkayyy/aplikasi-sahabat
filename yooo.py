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

st.write("**Kamu siapa? Ketik namamu ya:**")

nama_dia = st.text_input(
    "Nama kamu:"
)

if st.button("Buka"):
    ketemu = -1
    for i in range(len(data)):
        nama_lengkap = data[i]["nama"].lower()
        potongan = nama_lengkap.split("/")
        if nama_dia.strip().lower() == nama_lengkap:
            ketemu = i
        if nama_dia.strip().lower() in potongan:
            ketemu = i
    st.session_state.ketemu = ketemu

if "ketemu" in st.session_state:
    if st.session_state.ketemu == -1:
        st.warning(
            "Namamu nggak ada di daftar"
        )
    else:
        s = data[st.session_state.ketemu]
        st.success(
            f"Hai {s['nama']}!"
        )
        st.info(
            f"Makanan favorit: {s['makanan']}\n\n"
            f"Kenangan: {s['kenangan']}\n\n"
            f"Pesan buat kamu: {s.get('pesan', '')}"
        )
        st.write("**Wishlist kamu apa? Isi sendiri ya:**")
        with st.form("isi_wishlist"):
            wishlist_dia = st.text_input(
                "Wishlist Dia:",
                value=s.get("wishlist", "")
            )
            tombol_simpan = st.form_submit_button(
                "Simpan Wishlist"
            )
        if tombol_simpan:
            s["wishlist"] = wishlist_dia.strip()
            simpan(data)
            st.success(
                "Wishlist kamu udah kesimpen!"
            )

with st.expander("Tambah Sahabat"):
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
                "wishlist": ""
            })
            simpan(data)
            st.success(
                f"{nama.strip()} udah ditambahin!"
            )

with st.expander("Daftar Sahabatku"):
    for s in data:
        st.write(
            f"{s['nama']} - suka {s['makanan']}"
        )
        if s.get("wishlist", ""):
            st.write(
                f"Wishlist Dia: {s['wishlist']}"
            )