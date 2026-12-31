import streamlit as st

st.set_page_config(page_title="Aplikasi Sahabat", page_icon="💗")

st.markdown("""
<style>
.stApp { background-color: #ffe4ec; }
h1, h2, h3, p { color: #c2185b; text-align: center; }
</style>
""", unsafe_allow_html=True)

st.title("💗 Aplikasi Sahabat 💗")
st.write("Halo sahabatku! Selamat datang di aplikasiku")

nama = st.text_input("Nama kamu siapa?")
makanan = st.text_input("Makanan kesukaan kamu apa?")
wishlist = st.text_area("Wishlist kamu apa?")

if st.button("Klik aku 💕"):
    if nama and makanan and wishlist:
        st.success(f"Halo {nama}! Kamu sahabat terbaikku 💗")
        st.write(f"🍽️ Makanan kesukaanmu: {makanan}")
        st.write(f"✨ Wishlist kamu: {wishlist}")
        st.balloons()
    else:
        st.warning("Isi semuanya dulu yaa")