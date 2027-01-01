# Salomo Reinhard - 140810250034
# Proyek Aljabar Linier - B - 2026

SKRIP_AWAL = """<script>
(function () {
  // web selalu gelap, tema bawaan streamlit ikut dikunci
  localStorage.removeItem("tema");
  localStorage.setItem("stActiveTheme-" + location.pathname + "-v2", '"Dark"');
})();
</script>"""

BERANDA_JS = """
export default function () {
  if (document.getElementById("beranda")) {
    return;
  }

  document.body.insertAdjacentHTML("beforeend", `<div id="beranda">
  <nav><span class="merek"><svg class="logo" viewBox="0 0 48 48" aria-hidden="true"><path d="M14 6H7v36h7M34 6h7v36h-7"/><circle cx="16" cy="15" r="3.6"/><circle cx="24" cy="24" r="3.6"/><circle cx="32" cy="33" r="3.6"/></svg>Hitung Matriks</span></nav>
  <div class="hero">
    <div class="teks">
      <span class="cap">PROYEK ALJABAR LINEAR</span>
      <h1>Hitung Matriks</h1>
      <div class="semboyan">Tinggal pilih, masukin angka, beres.</div>
      <p>Alat bantu hitung RREF, determinan, invers, sama SPL (maks. 4 persamaan 5 variabel), lengkap sama urutan OBE-nya.</p>
      <button class="mulai">Mulai Hitung &rarr;</button>
      <div class="pil"><button data-menu="RREF">RREF</button><button data-menu="Determinan">Determinan</button><button data-menu="Invers">Invers</button><button data-menu="SPL">SPL</button></div>
    </div>
    <div class="panggung" aria-hidden="true"><div class="besar"></div><div class="operasi"></div></div>
  </div>
  <section><h2>Cara Pakai</h2><div class="deret">
    <div><b>1. Pilih menu</b><p>Tentukan mau RREF, Determinan, Invers, atau SPL, terus atur ordo.</p></div>
    <div><b>2. Isi matriks</b><p>Bisa bulat, koma, atau pecahan. Kalau males ngetik, pakai tombol contoh.</p></div>
    <div><b>3. Tekan Hitung</b><p>Lihat hasilnya, putar langkah per baris, atau download outputnya.</p></div></div></section>
  <section><h2>Ringkasan Materi</h2><div class="deret">
    <div><b>RREF</b><p>Gauss-Jordan: ambil pivot, tukar baris seperlunya, jadiin 1, lalu nol-in kolomnya.</p></div>
    <div><b>Determinan</b><p>Perkalian pivot; setiap kali tukar baris tandanya dibalik. Tanpa pivot = 0.</p></div>
    <div><b>Invers</b><p>Reduksi [A | I] jadi [I | A⁻¹]. Kalau singular berarti gak ada invers.</p></div>
    <div><b>SPL</b><p>Reduksi [A | b]. Muncul 0 = k berarti inkonsisten; variabel bebas = tak berhingga.</p></div></div></section>
  </div><div id="bilah">Hitung Matriks</div><button id="tombol-beranda">Beranda</button>`);
  const layar = document.getElementById("beranda");

  // ilustrasi OBE aja di halaman depan
  const reduksi = [
    ["Matriks awal", 0, [[1, 2, 1], [2, 5, 3], [1, 3, 3]]],
    ["B2 = B2 - (2) × B1", 2, [[1, 2, 1], [0, 1, 1], [1, 3, 3]]],
    ["B3 = B3 - (1) × B1", 3, [[1, 2, 1], [0, 1, 1], [0, 1, 2]]],
    ["B1 = B1 - (2) × B2", 1, [[1, 0, -1], [0, 1, 1], [0, 1, 2]]],
    ["B3 = B3 - (1) × B2", 3, [[1, 0, -1], [0, 1, 1], [0, 0, 1]]],
    ["B1 = B1 - (-1) × B3", 1, [[1, 0, 0], [0, 1, 1], [0, 0, 1]]],
    ["B2 = B2 - (1) × B3", 2, [[1, 0, 0], [0, 1, 0], [0, 0, 1]]],
    ["Matriks identitas", 0, [[1, 0, 0], [0, 1, 0], [0, 0, 1]]]
  ];
  const besar = layar.querySelector(".besar");
  const operasi = layar.querySelector(".operasi");
  for (let i = 0; i < 9; i++) {
    besar.appendChild(document.createElement("span"));
  }

  function tampilReduksi(nomor) {
    const [nama, baris, A] = reduksi[nomor];
    operasi.textContent = nama;
    for (let i = 0; i < 3; i++) {
      for (let j = 0; j < 3; j++) {
        const sel = besar.children[i * 3 + j];
        const angka = String(A[i][j]).replace("-", "−");
        let kelas = "";
        if (i === baris - 1) {
          kelas = "baris";
        }
        if (nomor === reduksi.length - 1 && i === j) {
          kelas = "pivot";
        }
        sel.textContent = angka;
        sel.className = kelas;
      }
    }
  }

  let urutan = 0;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) {
    urutan = reduksi.length - 1;
  } else {
    setInterval(function () {
      if (document.hidden || layar.classList.contains("tutup")) {
        return;
      }
      urutan = (urutan + 1) % reduksi.length;
      tampilReduksi(urutan);
    }, 2200);
  }
  tampilReduksi(urutan);

  const aplikasi = document.querySelector(".stApp");

  function bukaBeranda() {
    layar.classList.remove("tutup");
    aplikasi.inert = true;
    aplikasi.style.visibility = "hidden";
  }

  function tutupBeranda() {
    layar.classList.add("tutup");
    aplikasi.inert = false;
    aplikasi.style.visibility = "";
  }

  layar.querySelector(".mulai").onclick = tutupBeranda;
  document.getElementById("tombol-beranda").onclick = bukaBeranda;

  const tombolMenu = layar.querySelectorAll("[data-menu]");
  for (let i = 0; i < tombolMenu.length; i++) {
    tombolMenu[i].onclick = function () {
      document.querySelectorAll('[role="tab"]')[i].click();
      tutupBeranda();
    };
  }

  bukaBeranda();
}
"""

PEMUTAR_JS = """
export default function ({ data, parentElement }) {
  parentElement.querySelector(".bingkai").innerHTML = `
    <div class="ket"></div>
    <div class="alasan"></div>
    <div class="layar"></div>
    <div class="jalur"><div></div></div>
    <div class="tombol"><button>Mundur</button><button class="utama">Putar</button><button>Lanjut</button></div>
    <div class="nomor"></div>`;
  const layar = parentElement.querySelector(".layar");
  const [mundur, putar, maju] = parentElement.querySelectorAll("button");

  const daftar = [{ teks: "Matriks awal", alasan: "Belum ada OBE yang jalan.", m: data.awal }].concat(data.langkah);
  const akhir = daftar.length - 1;
  let posisi = 0;
  let timer = null;

  function geserBaris(el, dari) {
    el.animate(
      [{ transform: "translateY(" + dari + "px)" }, { transform: "none" }],
      { duration: 600, easing: "ease-in-out" }
    );
  }

  function tampil(pakaiAnimasi) {
    const kini = daftar[posisi];
    let isi = "";
    for (let i = 0; i < kini.m.length; i++) {
      const berubah = posisi > 0 && daftar[posisi - 1].m[i].join() !== kini.m[i].join();
      isi += berubah ? '<div class="baris aktif">' : '<div class="baris">';
      for (let j = 0; j < kini.m[i].length; j++) {
        isi += j === data.batas ? '<span class="pisah">' : "<span>";
        isi += kini.m[i][j] + "</span>";
      }
      isi += "</div>";
    }
    layar.innerHTML = '<div class="matriks">' + isi + "</div>";

    parentElement.querySelector(".ket").textContent = kini.teks;
    parentElement.querySelector(".alasan").textContent = kini.alasan;
    parentElement.querySelector(".nomor").textContent = "Step " + posisi + " / " + akhir;
    parentElement.querySelector(".jalur div").style.transform = "scaleX(" + posisi / akhir + ")";
    mundur.disabled = posisi === 0;
    maju.disabled = posisi === akhir;

    if (!pakaiAnimasi || matchMedia("(prefers-reduced-motion: reduce)").matches) {
      return;
    }
    const tukar = kini.teks.match(/^Tukar B(\\d+) dengan B(\\d+)/);
    if (tukar) {
      const baris = layar.querySelectorAll(".baris");
      const a = baris[tukar[1] - 1];
      const b = baris[tukar[2] - 1];
      const jarak = b.offsetTop - a.offsetTop;
      geserBaris(a, jarak);
      geserBaris(b, -jarak);
    }
  }

  function henti() {
    clearInterval(timer);
    timer = null;
    putar.textContent = "Putar";
  }

  function pindah(ke) {
    posisi = ke;
    tampil(true);
    if (posisi === akhir) {
      henti();
    }
  }

  putar.onclick = function () {
    if (timer) {
      henti();
      return;
    }
    if (posisi === akhir) {
      posisi = 0;
      tampil(false);
    }
    putar.textContent = "Pause";
    timer = setInterval(function () {
      pindah(posisi + 1);
    }, 1500);
  };
  mundur.onclick = function () {
    henti();
    pindah(posisi - 1);
  };
  maju.onclick = function () {
    henti();
    pindah(posisi + 1);
  };

  tampil(false);
  return function () {
    clearInterval(timer);
  };
}
"""

GRAFIK_JS = """
export default function ({ data, parentElement }) {
  parentElement.querySelector(".grafik").innerHTML = data;
}
"""
