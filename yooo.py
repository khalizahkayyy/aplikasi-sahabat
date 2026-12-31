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

if st.button("Klik aku 💕"):
    if nama:
        st.success(f"Halo {nama}! Kamu sahabat terbaikku 💗")
        st.balloons()
    else:
        st.warning("Isi namanya dulu yaa")