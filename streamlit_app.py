# Salomo Reinhard - 140810250034
#Proyek Aljabar Linier - B - 2026

import streamlit as st

from gaya import GAYA, GAYA_GELAP, JUDUL, IKON_TAB
from skrip import TOMBOL_TEMA, BERANDA_JS
from tampilan import (
    teks_matriks, animasi_contoh, pilih_ukuran, tombol_contoh, formulir, baca_matriks,
    hasil_rref, hasil_determinan, hasil_invers, hasil_spl, tombol_unduh, tampil_langkah,
)


def panel(menu):
    m, n = pilih_ukuran(menu)
    tombol_contoh(menu)
    masukan, hitung = formulir(menu, m, n)

    if "baru_diisi" in st.session_state:
        menu_contoh, data = st.session_state["baru_diisi"]
        if menu_contoh == menu:
            del st.session_state["baru_diisi"]
            animasi_contoh(menu, data)

    if not hitung:
        return
    M = baca_matriks(menu, masukan)
    if M is None:
        return

    st.subheader("Hasil")
    if menu == "RREF":
        langkah, ringkas, bukti = hasil_rref(M)
    elif menu == "Determinan":
        langkah, ringkas, bukti = hasil_determinan(M)
    elif menu == "Invers":
        langkah, ringkas, bukti = hasil_invers(M)
    else:
        langkah, ringkas, bukti = hasil_spl(M)

    entri = f"{menu}\nMasukan:\n{teks_matriks(M)}\n{ringkas}"
    if len(riwayat) == 0 or riwayat[0] != entri:
        riwayat.insert(0, entri)
        if len(riwayat) > 5:
            riwayat.pop()

    tombol_unduh(menu, entri, bukti, langkah)
    tampil_langkah(menu, M, langkah)


st.set_page_config(page_title="Kalkulator Aljabar Linear", page_icon=IKON_TAB)
st.markdown(GAYA, unsafe_allow_html=True)
st.markdown(JUDUL, unsafe_allow_html=True)
st.markdown(GAYA_GELAP, unsafe_allow_html=True)
st.html(TOMBOL_TEMA, unsafe_allow_javascript=True)

beranda = st.components.v2.component("halaman_awal", html="<div></div>", js=BERANDA_JS)
beranda(key="beranda")

if "riwayat" not in st.session_state:
    st.session_state["riwayat"] = []
riwayat = st.session_state["riwayat"]

daftar_menu = ["RREF", "Determinan", "Invers", "SPL"]
tab = st.tabs(daftar_menu)
for i in range(len(daftar_menu)):
    with tab[i]:
        with st.container(key="kartu_" + daftar_menu[i]):
            panel(daftar_menu[i])

with st.expander(f"Riwayat perhitungan ({len(riwayat)})"):
    if len(riwayat) == 0:
        st.write("Belum ada perhitungan.")
    for entri in riwayat:
        st.code(entri, language=None)
