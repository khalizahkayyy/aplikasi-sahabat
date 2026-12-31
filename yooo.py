import streamlit as st

st.title("Aplikasi Sahabat")
st.write("Halo sahabat, selamat datang!")

nama = st.text_input("Nama kamu siapa?")

if st.button("Sapa aku"):
    st.success(f"Halo {nama}, senang bertemu denganmu!")
