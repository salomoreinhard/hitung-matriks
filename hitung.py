# Salomo Reinhard - 140810250034
#Proyek Aljabar Linier - B - 2026

def fpb(a, b):
    while b != 0:
        sisa = a % b
        a = b
        b = sisa
    return abs(a)


class Pecahan:
    def __init__(self, n, d=1):
        if d == 0:
            raise ValueError("Penyebut pecahan tidak boleh nol.")
        if d < 0:
            n = -n
            d = -d
        bagi = fpb(n, d)
        self.n = n // bagi
        self.d = d // bagi

    def __add__(self, lain):
        return Pecahan(self.n * lain.d + lain.n * self.d, self.d * lain.d)

    def __sub__(self, lain):
        return Pecahan(self.n * lain.d - lain.n * self.d, self.d * lain.d)

    def __mul__(self, lain):
        return Pecahan(self.n * lain.n, self.d * lain.d)

    def __truediv__(self, lain):
        return Pecahan(self.n * lain.d, self.d * lain.n)

    def __neg__(self):
        return Pecahan(-self.n, self.d)

    def nol(self):
        return self.n == 0

    def __str__(self):
        if self.d == 1:
            return str(self.n)
        return str(self.n) + "/" + str(self.d)


def baca(teks):
    isi = teks.strip()
    isi = isi.replace(",", ".")
    isi = isi.replace("−", "-")  
    if isi == "":
        return Pecahan(0)

    try:
        penyebut = 1
        if "/" in isi:
            isi, bawah = isi.split("/", 1)
            penyebut = int(bawah)

        if "." in isi:
            depan, belakang = isi.split(".", 1)
            if belakang != "" and not belakang.isdigit():
                raise ValueError
            pembilang = int(depan + belakang)
            penyebut = penyebut * 10 ** len(belakang)
        else:
            pembilang = int(isi)
    except ValueError:
        raise ValueError(f'Input "{teks}" bukan angka yang valid.')
    return Pecahan(pembilang, penyebut)


def salin(M):
    hasil = []
    for baris in M:
        hasil.append(baris[:])
    return hasil


def rref(M, batas):
    A = salin(M)
    m = len(A)
    n = len(A[0])
    langkah = []
    pivot = []
    tukar = 0
    hasil_kali = Pecahan(1)
    r = 0

    for k in range(batas):
        p = r
        while p < m and A[p][k].nol():
            p += 1
        if p == m:
            continue

        if p != r:
            temp = A[r]
            A[r] = A[p]
            A[p] = temp
            tukar += 1
            teks = f"Tukar B{r + 1} dengan B{p + 1}"
            alasan = f"B{r + 1} bernilai 0 di kolom {k + 1}, jadi tidak bisa menjadi pivot. B{p + 1} bukan 0 di kolom itu."
            langkah.append((teks, alasan, salin(A)))

        c = A[r][k]
        hasil_kali = hasil_kali * c
        if str(c) != "1":
            for j in range(n):
                A[r][j] = A[r][j] / c
            teks = f"B{r + 1} dibagi {c}"
            alasan = f"Pivot di kolom {k + 1} bernilai {c}. Dibagi {c} supaya menjadi 1."
            langkah.append((teks, alasan, salin(A)))

        for i in range(m):
            if i == r or A[i][k].nol():
                continue
            f = A[i][k]
            for j in range(n):
                A[i][j] = A[i][j] - f * A[r][j]
            if i > r:
                posisi = "bawah"
            else:
                posisi = "atas"
            teks = f"B{i + 1} = B{i + 1} − ({f}) × B{r + 1}"
            alasan = f"Elemen di {posisi} pivot kolom {k + 1} bernilai {f}. Dibuat 0 dengan perhitungan {f} − ({f}) × 1 = 0."
            langkah.append((teks, alasan, salin(A)))

        pivot.append(k)
        r += 1

    return A, langkah, pivot, tukar, hasil_kali


def determinan(M):
    A, langkah, pivot, tukar, hasil_kali = rref(M, len(M))
    if len(pivot) < len(M):
        return Pecahan(0), langkah
    if tukar % 2 == 1:
        hasil_kali = -hasil_kali
    return hasil_kali, langkah


def rincian_determinan(langkah):
    tukar = 0
    pembagi = []
    for teks, alasan, A in langkah:
        if teks.startswith("Tukar"):
            tukar += 1
        elif " dibagi " in teks:
            pembagi.append(teks.split(" dibagi ")[1])
    return tukar, pembagi


def tempel_identitas(M):
    n = len(M)
    hasil = salin(M)
    for i in range(n):
        for j in range(n):
            if i == j:
                hasil[i].append(Pecahan(1))
            else:
                hasil[i].append(Pecahan(0))
    return hasil


def invers(M):
    n = len(M)
    A, langkah, pivot, tukar, hasil_kali = rref(tempel_identitas(M), n)
    if len(pivot) < n:
        return None, langkah
    hasil = []
    for baris in A:
        hasil.append(baris[n:])
    return hasil, langkah


def tambah_suku(teks, a, nama):
    if a.nol():
        return teks
    if a.n < 0:
        nilai = -a
        if teks == "":
            tanda = "−"
        else:
            tanda = " − "
    else:
        nilai = a
        if teks == "":
            tanda = ""
        else:
            tanda = " + "

    if str(nilai) == "1":
        koefisien = ""
    elif nilai.d == 1:
        koefisien = str(nilai)
    else:
        koefisien = f"({nilai})"
    return teks + tanda + koefisien + nama


def cari_bebas(n, pivot):
    bebas = []
    for j in range(n):
        if j not in pivot:
            bebas.append(j)
    return bebas


def spl(G):
    n = len(G[0]) - 1
    A, langkah, pivot, tukar, hasil_kali = rref(G, n)

    for i in range(len(pivot), len(A)):
        if not A[i][n].nol():
            return "tidak ada", [], langkah

    bebas = cari_bebas(n, pivot)
    x = [""] * n
    huruf = "rstuv"
    for i in range(len(bebas)):
        x[bebas[i]] = huruf[i]

    for i in range(len(pivot)):
        teks = ""
        if not A[i][n].nol():
            teks = str(A[i][n])
        for j in bebas:
            teks = tambah_suku(teks, -A[i][j], x[j])
        if teks == "":
            teks = "0"
        x[pivot[i]] = teks

    if len(bebas) > 0:
        return "tak hingga", x, langkah
    return "tunggal", x, langkah


def kali(A, B):
    hasil = []
    for i in range(len(A)):
        baris = []
        for j in range(len(B[0])):
            total = Pecahan(0)
            for k in range(len(B)):
                total = total + A[i][k] * B[k][j]
            baris.append(total)
        hasil.append(baris)
    return hasil


def periksa_invers(M, inv):
    H = kali(M, inv)
    benar = True
    for i in range(len(H)):
        for j in range(len(H)):
            if i == j and str(H[i][j]) != "1":
                benar = False
            if i != j and not H[i][j].nol():
                benar = False
    return benar, H


def solusi_angka(G, nilai):
    n = len(G[0]) - 1
    A, langkah, pivot, tukar, hasil_kali = rref(G, n)
    bebas = cari_bebas(n, pivot)
    x = [Pecahan(0)] * n
    for i in range(len(bebas)):
        x[bebas[i]] = Pecahan(nilai[i])
    for i in range(len(pivot)):
        total = A[i][n]
        for j in bebas:
            total = total - A[i][j] * x[j]
        x[pivot[i]] = total
    return x


def substitusi(G, x):
    n = len(x)
    daftar = []
    for baris in G:
        kiri = Pecahan(0)
        suku = []
        for j in range(n):
            kiri = kiri + baris[j] * x[j]
            if not baris[j].nol():
                suku.append(f"({baris[j]})({x[j]})")
        if len(suku) == 0:
            suku.append("0")
        teks = " + ".join(suku) + " = " + str(kiri)
        benar = (kiri - baris[n]).nol()
        if not benar:
            teks += f", seharusnya {baris[n]}"
        daftar.append((benar, teks))
    return daftar


def semua_benar(daftar):
    for benar, teks in daftar:
        if not benar:
            return False
    return True


def periksa_spl(G, banyak):
    nilai = []
    for i in range(banyak):
        nilai.append(i + 1)
    contoh = substitusi(G, solusi_angka(G, nilai))
    benar = semua_benar(contoh)

    nilai = [0] * banyak
    if not semua_benar(substitusi(G, solusi_angka(G, nilai))):
        benar = False
    for i in range(banyak):
        nilai = [0] * banyak
        nilai[i] = 1
        if not semua_benar(substitusi(G, solusi_angka(G, nilai))):
            benar = False
    return benar, contoh
