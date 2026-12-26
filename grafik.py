# Salomo Reinhard - 140810250034
#Proyek Aljabar Linier - B - 2026

import streamlit as st

from hitung import Pecahan, tambah_suku
from gaya import GRAFIK_CSS
from skrip import GRAFIK_JS


WARNA_GARIS = ["#0a84ff", "#ff9f0a", "#bf5af2", "#30b158"]


def teks_persamaan(baris):
    n = len(baris) - 1
    teks = ""
    for i in range(n):
        teks = tambah_suku(teks, baris[i], "x" + str(i + 1))
    if teks == "":
        teks = "0"
    return teks + " = " + str(baris[n])


def titik_dekat(a, b, c):
    bawah = a * a + b * b
    return a * c / bawah, b * c / bawah


def titik_penting(garis):
    titik = []
    for i in range(len(garis)):
        for j in range(i):
            a, b, c = garis[i]
            d, e, f = garis[j]
            det = a * e - b * d
            if not det.nol():
                x = (c * e - b * f) / det
                y = (a * f - c * d) / det
                titik.append((x, y))
    if len(titik) == 0:
        for a, b, c in garis:
            titik.append(titik_dekat(a, b, c))
    return titik


def desimal(x):
    return x.n / x.d


def berimpit(garis1, garis2):
    a, b, c = garis1
    d, e, f = garis2
    return (a * e - b * d).nol() and (a * f - c * d).nol() and (b * f - c * e).nol()


def ruas(x1, y1, x2, y2, gaya):
    return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" {gaya}/>'


def jarak_kisi(R):
    minimal = R / 4
    pangkat = 10.0 ** int(f"{minimal:e}".split("e")[1])
    for k in [1, 2, 5]:
        if k * pangkat >= minimal:
            return k * pangkat
    return 10 * pangkat


def gambar_garis(garis, titik):
    xs = []
    ys = []
    try:
        for x, y in titik:
            xs.append(desimal(x))
            ys.append(desimal(y))
    except OverflowError:
        return None

    px = (min(xs) + max(xs)) / 2
    py = (min(ys) + max(ys)) / 2
    lebar = max(max(xs) - min(xs), max(ys) - min(ys))
    for nilai in xs + ys:
        if abs(nilai) > 1e9:
            return None
    if lebar > 0 and lebar < 1e-6 * (1 + abs(px) + abs(py)):
        return None

    if lebar > 0 and lebar < 0.5:
        R = lebar * 8
    else:
        R = max(5, lebar * 0.8)
    jarak = jarak_kisi(R)
    svg = ""
    tulisan = ""

    for k in range(int((px - R) // jarak) + 1, int((px + R) // jarak) + 1):
        x = 160 + (k * jarak - px) / R * 160
        if k == 0:
            kelas = 'class="sumbu"'
        else:
            kelas = 'class="kisi"'
        svg += ruas(x, 0, x, 320, kelas)
        if x > 14 and x < 296:
            tulisan += f'<text x="{x:.2f}" y="314" text-anchor="middle">{k * jarak:.10g}</text>'

    for k in range(int((py - R) // jarak) + 1, int((py + R) // jarak) + 1):
        y = 160 - (k * jarak - py) / R * 160
        if k == 0:
            kelas = 'class="sumbu"'
        else:
            kelas = 'class="kisi"'
        svg += ruas(0, y, 320, y, kelas)
        if y > 14 and y < 296:
            tulisan += f'<text x="5" y="{y + 3.5:.2f}">{k * jarak:.10g}</text>'

    for i in range(len(garis)):
        a, b, c = garis[i]

        besar = Pecahan(abs(a.n), a.d) + Pecahan(abs(b.n), b.d)
        ux = desimal(-b / besar)
        uy = desimal(a / besar)
        panjang = (ux * ux + uy * uy) ** 0.5
        if ux < 0 or (ux == 0 and uy < 0):
            panjang = -panjang
        ux = ux / panjang
        uy = uy / panjang

        x, y = titik_dekat(a, b, c)
        x = desimal(x) - px
        y = desimal(y) - py
        t = x * ux + y * uy
        x = (x - t * ux) / R * 160
        y = (y - t * uy) / R * 160

        gaya = f'stroke="{WARNA_GARIS[i]}" stroke-width="3"'
        for j in range(i):
            if berimpit(garis[i], garis[j]):
                gaya += f' stroke-dasharray="10 30" stroke-dashoffset="-{10 * i}"'
                break
        svg += ruas(160 + x - 320 * ux, 160 - y + 320 * uy, 160 + x + 320 * ux, 160 - y - 320 * uy, gaya)
    return svg + tulisan


def arti_tanpa_solusi(M, garis):
    for a, b, c in M:
        if a.nol() and b.nol() and not c.nol():
            return "Ada persamaan 0 = k yang tidak mungkin benar, jadi tidak ada titik yang memenuhi semuanya."
    for a, b, c in garis:
        if not (a * garis[0][1] - b * garis[0][0]).nol():
            return "Tidak ada satu titik pun yang dilalui semua garis, jadi tidak ada solusi."
    return "Ada garis yang sejajar dan tidak pernah bertemu, jadi tidak ada solusi."


def tampil_grafik(M, jenis, solusi):
    if len(M[0]) != 3:
        return
    garis = []
    nomor = []
    for i in range(len(M)):
        if M[i][0].nol() and M[i][1].nol():
            continue
        garis.append(M[i])
        nomor.append(i + 1)
    if len(garis) == 0:
        return

    st.subheader("Grafik")
    svg = gambar_garis(garis, titik_penting(garis))
    if svg is None:
        st.caption("Grafik tidak digambar karena angkanya terlalu besar atau garisnya terlalu rapat.")
        return

    if jenis == "tunggal":
        letak = f"({solusi[0]}, {solusi[1]})"
        arti = f"Semua garis bertemu di satu titik, yaitu (x1, x2) = {letak}."
        svg += f'<circle cx="160" cy="160" r="6"/><text class="titik" x="172" y="150">{letak}</text>'
    elif jenis == "tidak ada":
        arti = arti_tanpa_solusi(M, garis)
    elif len(garis) > 1:
        arti = "Semua garis berimpit, jadi setiap titik pada garis itu adalah solusi."
    else:
        arti = "Hanya ada satu garis, jadi setiap titik pada garis itu adalah solusi."

    isi = f'<svg viewBox="0 0 320 320" role="img" aria-label="{arti}">{svg}</svg>'
    isi += '<p class="redup">Mendatar: x1, tegak: x2.</p>'
    for i in range(len(garis)):
        isi += f'<p><i style="background:{WARNA_GARIS[i]}"></i>Persamaan {nomor[i]}: {teks_persamaan(garis[i])}</p>'
    isi += f"<p><b>{arti}</b></p>"
    grafik = st.components.v2.component("grafik_spl", html='<div class="grafik"></div>', css=GRAFIK_CSS, js=GRAFIK_JS)
    grafik(key="grafik", data=isi)
