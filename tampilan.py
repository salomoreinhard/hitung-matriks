# Salomo Reinhard - 140810250034
#Proyek Aljabar Linier - B - 2026

import streamlit as st

from hitung import (
    baca, rref, determinan, rincian_determinan, tempel_identitas, invers, spl, periksa_invers,
    periksa_spl,
)
from gaya import PEMUTAR_CSS
from skrip import PEMUTAR_JS
from grafik import tampil_grafik


CONTOH = {
    "RREF": [[0, 2, 4, 2], [1, 1, 1, 3], [2, 4, 6, 8]],
    "Determinan": [[2, 1, 3], [1, 0, 2], [4, 1, 8]],
    "Invers": [[2, 1, 1], [1, 3, 2], [1, 0, 0]],
    "SPL": [[1, 1, 1, 1, 1, 5], [0, 1, 2, 0, 1, 3], [1, 0, 0, 1, 0, 2], [2, 1, 1, 2, 1, 7]],
}


KASUS = {
    "Determinan": {
        "Contoh singular": [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    },
    "Invers": {
        "Contoh singular": [[1, 2, 1], [2, 4, 2], [3, 1, 5]],
    },
    "SPL": {
        "Contoh solusi tunggal": [[1, 1, 1, 1, 5], [1, -1, 2, 1, 0], [2, 1, -1, 1, 8], [1, 2, 1, -1, 1]],
        "Contoh tanpa solusi": [[1, 1, 1, 6], [1, 2, 3, 10], [2, 3, 4, 20]],
    },
}


def sel_teks(A):
    hasil = []
    for baris in A:
        isi = []
        for x in baris:
            isi.append(str(x))
        hasil.append(isi)
    return hasil


def teks_matriks(A):
    hasil = []
    for baris in sel_teks(A):
        hasil.append("  ".join(baris))
    return "\n".join(hasil)


def kurung(A, pisah=-1, jeda=0):
    isi = ""
    for i in range(len(A)):
        for j in range(len(A[i])):
            atribut = ""
            if j == pisah:
                atribut += ' class="pisah"'
            if jeda > 0:
                atribut += f' style="animation-delay:{(i + j) * jeda:.2f}s"'
            isi += f"<span{atribut}>{A[i][j]}</span>"
    return f'<div class="kurung" style="grid-template-columns:repeat({len(A[0])},auto)">{isi}</div>'


# namanya dibuat beda terus supaya browser memutar animasinya lagi setiap kali Hitung ditekan
def nama_animasi():
    if "animasi" not in st.session_state:
        st.session_state["animasi"] = 0
    st.session_state["animasi"] += 1
    return "gerak" + str(st.session_state["animasi"])


def gelombang(A, label=""):
    nama = nama_animasi()
    st.html(f"""<style>
        @keyframes {nama} {{ from {{ opacity: 0; transform: translateY(12px) scale(.7) }} }}
        .{nama} span {{ animation: {nama} .45s var(--pantul) backwards }}
        </style>
        <div class="hasil {nama}">{label}{kurung(A, jeda=0.09)}</div>""")


def animasi_contoh(menu, data):
    nama = nama_animasi()
    gaya = f"@keyframes {nama} {{ from {{ opacity: 0; transform: translateY(-10px) scale(.5) }} }}\n"
    jeda = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            kotak = f".st-key-{menu}_{i}_{j} input"
            gaya += f"{kotak} {{ animation: {nama} .35s var(--pantul) {jeda:.2f}s backwards }}\n"
            jeda += 0.06
    st.html(f"<style>{gaya}</style>")


def getar(elemen, warna=""):
    nama = nama_animasi()
    st.html(f"""<style>
        @keyframes {nama} {{
            20%, 60% {{ transform: translateX(-7px) }}
            40%, 80% {{ transform: translateX(7px) }}
        }}
        {elemen} {{ animation: {nama} .45s ease-in-out !important; {warna} }}
        </style>""")


def isi_contoh(menu, data):
    st.session_state["baru_diisi"] = (menu, data)
    if menu == "Determinan" or menu == "Invers":
        st.session_state[menu + "_n"] = len(data)
    elif menu == "SPL":
        st.session_state["SPL_b"] = len(data)
        st.session_state["SPL_k"] = len(data[0]) - 1
    else:
        st.session_state[menu + "_b"] = len(data)
        st.session_state[menu + "_k"] = len(data[0])
    for i in range(len(data)):
        for j in range(len(data[i])):
            st.session_state[f"{menu}_{i}_{j}"] = str(data[i][j])


def kosongkan(menu):
    for kunci in list(st.session_state):
        if kunci.startswith(menu + "_") and kunci.count("_") == 2:
            st.session_state[kunci] = ""


def input_ukuran(tempat, label, kunci, awal, maks):
    if kunci not in st.session_state:
        st.session_state[kunci] = awal
    return tempat.number_input(label, 1, maks, key=kunci)


def pilih_ukuran(menu):
    if menu == "Determinan" or menu == "Invers":
        n = input_ukuran(st, "Ordo matriks", menu + "_n", 3, 6)
        return n, n

    kiri, kanan = st.columns(2)
    if menu == "RREF":
        m = input_ukuran(kiri, "Baris", "RREF_b", 3, 6)
        n = input_ukuran(kanan, "Kolom", "RREF_k", 4, 7)
        return m, n
    m = input_ukuran(kiri, "Persamaan", "SPL_b", 4, 4)
    n = input_ukuran(kanan, "Variabel", "SPL_k", 5, 5)
    return m, n + 1


def tombol_contoh(menu):
    kiri, kanan = st.columns(2)
    kiri.button("Isi contoh", key="contoh_" + menu, on_click=isi_contoh, args=(menu, CONTOH[menu]), use_container_width=True)
    kanan.button("Kosongkan", key="hapus_" + menu, on_click=kosongkan, args=(menu,), use_container_width=True)
    if menu not in KASUS:
        return
    kolom = st.columns(len(KASUS[menu]))
    i = 0
    for tulisan in KASUS[menu]:
        data = KASUS[menu][tulisan]
        kolom[i].button(tulisan, key=f"kasus{i}_{menu}", on_click=isi_contoh, args=(menu, data), use_container_width=True)
        i += 1


def formulir(menu, m, n):
    masukan = []
    with st.form("form_" + menu):
        if menu == "SPL":
            st.caption("Koefisien x1 … xn, lalu konstanta b di kolom terakhir. Dengan 2 variabel, grafiknya ikut tampil.")
            kolom = st.columns(n)
            for j in range(n):
                if j == n - 1:
                    judul = "b"
                else:
                    judul = "x" + str(j + 1)
                kolom[j].markdown(f"<p style='text-align:center'><b>{judul}</b></p>", unsafe_allow_html=True)

        for i in range(m):
            kolom = st.columns(n)
            baris = []
            for j in range(n):
                isi = kolom[j].text_input(
                    f"baris {i + 1} kolom {j + 1}",
                    key=f"{menu}_{i}_{j}",
                    placeholder="0",
                    label_visibility="collapsed",
                )
                baris.append(isi)
            masukan.append(baris)
        hitung = st.form_submit_button("Hitung →", type="primary", use_container_width=True)
    st.caption("Isi bilangan bulat, desimal, atau pecahan (3/4). Kotak kosong dianggap 0.")
    return masukan, hitung


def baca_matriks(menu, masukan):
    M = []
    salah = []
    pesan = ""
    for i in range(len(masukan)):
        baris = []
        for j in range(len(masukan[i])):
            try:
                baris.append(baca(masukan[i][j]))
            except ValueError as e:
                salah.append(f".st-key-{menu}_{i}_{j} [data-testid=stTextInputRootElement]")
                pesan = str(e)
        M.append(baris)

    if len(salah) > 0:
        st.error(pesan)
        getar(",".join(salah), "border-color:#ff453a!important")
        return None
    return M


def tampil_periksa(benar, isi):
    st.subheader("Pemeriksaan jawaban")
    if benar:
        st.success("Jawaban terbukti benar ✓")
    else:
        st.error("Jawaban tidak lolos pemeriksaan.")
    st.html(f'<div class="langkah bukti">{isi}</div>')


def hasil_rref(M):
    A, langkah, pivot, tukar, hasil_kali = rref(M, len(M[0]))
    rank = len(pivot)
    st.success(f"Bentuk eselon baris tereduksi (rank = {rank})")
    gelombang(A)
    return langkah, f"RREF (rank = {rank}):\n{teks_matriks(A)}", ""


def hasil_determinan(M):
    det, langkah = determinan(M)
    st.success(f"det(A) = {det}")
    if det.nol():
        st.info("Matriks singular karena ada kolom tanpa pivot.")
        return langkah, f"det(A) = {det}", ""

    st.caption("det(A) = hasil kali semua pembagi pivot, tandanya dibalik setiap kali baris ditukar.")
    tukar, pembagi = rincian_determinan(langkah)
    faktor = []
    for x in pembagi:
        if x[0] == "-" or "/" in x:
            x = f"({x})"
        faktor.append(x)
    if len(pembagi) == 0:
        teks_faktor = "1"
        teks_pembagi = "tidak ada, semua pivot sudah 1"
    else:
        teks_faktor = " × ".join(faktor)
        teks_pembagi = ", ".join(pembagi)

    st.subheader("Rincian determinan")
    isi = f"<p>Baris ditukar: {tukar} kali, jadi tandanya (−1)<sup>{tukar}</sup>.</p>"
    isi += f'<p style="animation-delay:.3s">Pembagi pivot: {teks_pembagi}.</p>'
    isi += f'<p style="animation-delay:.6s"><b>det(A) = (−1)<sup>{tukar}</sup> × {teks_faktor} = {det}</b></p>'
    st.html(f'<div class="langkah bukti">{isi}</div>')
    return langkah, f"det(A) = {det}\nRincian: (−1)^{tukar} × {teks_faktor} = {det}", ""


def hasil_invers(M):
    inv, langkah = invers(M)
    if inv is None:
        st.error("Matriks tidak punya invers karena singular (det = 0).")
        getar("[data-testid=stAlertContainer]")
        return langkah, "Tidak punya invers", ""

    st.success("Invers matriks")
    gelombang(inv, "<b><i>A</i><sup>−1</sup> =</b>")
    benar, kembali = periksa_invers(M, inv)
    isi = "<p>Matriks awal dikali inversnya harus menghasilkan matriks identitas.</p>"
    isi += '<div class="hasil" style="animation-delay:.3s">'
    isi += f"<b><i>A</i> × <i>A</i><sup>−1</sup> =</b>{kurung(kembali)}</div>"
    tampil_periksa(benar, isi)
    return langkah, "Invers:\n" + teks_matriks(inv), "A × invers A:\n" + teks_matriks(kembali)


def hasil_spl(M):
    jenis, solusi, langkah = spl(M)
    if jenis == "tidak ada":
        st.error("SPL tidak punya solusi (ada baris 0 = k dengan k ≠ 0).")
        getar("[data-testid=stAlertContainer]")
        tampil_grafik(M, jenis, solusi)
        return langkah, "SPL tidak punya solusi", ""

    if jenis == "tunggal":
        st.success("Solusi tunggal")
    else:
        st.success("Solusi tak hingga banyak")

    ringkas = []
    for i in range(len(solusi)):
        with st.container(key=f"x{i}"):
            st.markdown(f"**x{i + 1}** = {solusi[i]}")
        ringkas.append(f"x{i + 1} = {solusi[i]}")

    nama = nama_animasi()
    gaya = f"@keyframes {nama} {{ from {{ opacity: 0; transform: translateX(-18px) }} }}\n"
    for i in range(len(solusi)):
        gaya += f".st-key-x{i} {{ animation: {nama} .45s {i * 0.12:.2f}s backwards }}\n"
    st.html(f"<style>{gaya}</style>")

    if jenis == "tak hingga":
        st.caption("Parameter r, s, t, u, v adalah bilangan real sembarang.")
    tampil_grafik(M, jenis, solusi)
    bukti = bukti_spl(M, solusi)
    return langkah, "\n".join(ringkas), bukti


def bukti_spl(M, solusi):
    bebas = []
    for huruf in "rstuv":
        if huruf in solusi:
            bebas.append(huruf)
    benar, daftar = periksa_spl(M, len(bebas))

    judul = "Solusi dimasukkan kembali ke setiap persamaan."
    if len(bebas) > 0:
        nilai = []
        for i in range(len(bebas)):
            nilai.append(f"{bebas[i]} = {i + 1}")
        judul = "Contoh dengan " + ", ".join(nilai) + ", dimasukkan kembali ke setiap persamaan."

    isi = f"<p>{judul}</p>"
    bukti = judul
    for i in range(len(daftar)):
        cocok, teks = daftar[i]
        if cocok:
            tanda = "✓"
        else:
            tanda = "✗"
        teks = f"Persamaan {i + 1}: {teks} {tanda}"
        isi += f'<p style="animation-delay:{(i + 1) * 0.3:.2f}s">{teks}</p>'
        bukti += "\n" + teks
    tampil_periksa(benar, isi)
    return bukti


def tombol_unduh(menu, entri, bukti, langkah):
    isi = entri
    if bukti != "":
        isi += "\n\nPemeriksaan:\n" + bukti
    isi += "\n\nLangkah-langkah:\n"
    daftar = []
    for i in range(len(langkah)):
        teks, alasan, A = langkah[i]
        daftar.append(f"{i + 1}. {teks}\nAlasan: {alasan}\n{teks_matriks(A)}")
    isi += "\n\n".join(daftar)
    st.download_button(
        "Unduh hasil dan langkah",
        isi,
        file_name=f"hasil_{menu.lower()}.txt",
        on_click="ignore",
        key="unduh",
        use_container_width=True,
    )


def tampil_langkah(menu, M, langkah):
    st.subheader(f"Langkah-langkah ({len(langkah)})")
    awal = M
    batas = -1
    if menu == "Invers":
        st.caption("Operasi dilakukan pada matriks gabungan [A | I].")
        awal = tempel_identitas(M)
        batas = len(M)
    elif menu == "SPL":
        st.caption("Operasi dilakukan pada matriks diperbesar [A | b].")
        batas = len(M[0]) - 1

    if len(langkah) == 0:
        st.info("Tidak diperlukan operasi baris.")
        return

    data = []
    isi = ""
    for i in range(len(langkah)):
        teks, alasan, A = langkah[i]
        data.append({"teks": teks, "alasan": alasan, "m": sel_teks(A)})
        isi += f'<div class="langkah"><p><b>Langkah {i + 1}:</b> {teks}</p><p class="alasan">{alasan}</p>'
        isi += f'<div class="hasil">{kurung(A, batas)}</div></div>'
    pemutar = st.components.v2.component("pemutar_langkah", html='<div class="bingkai"></div>', css=PEMUTAR_CSS, js=PEMUTAR_JS)
    pemutar(key="pemutar_" + menu, data={"awal": sel_teks(awal), "batas": batas, "langkah": data})
    st.html(isi)
