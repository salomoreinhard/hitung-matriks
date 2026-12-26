# Salomo Reinhard - 140810250034
#Proyek Aljabar Linier - B - 2026

GAYA = """<style>
:root {
  --latar: #f5f5f7; --kartu: #ffffffe6; --isi: #eeeef0; --teks: #1d1d1f;
  --redup: #6e6e73; --garis: #0000001a; --seg: #e8e8ed; --aktif: #fff;
  --aksen: #1d1d1f; --tombol1: #1d1d1f; --tombol2: #48484a;
  --tombol: #ffffff; --w1: #0a84ff4d; --w2: #bf5af245; --w3: #ff375f36;
  --w4: #ff9f0a3d; --kaca: #f5f5f7b8; --tautan: #0066cc;
  --halus: cubic-bezier(.2, .8, .2, 1);
  --pantul: cubic-bezier(.3, 1.6, .5, 1);
  --geser: cubic-bezier(.22, 1, .36, 1);
}
@keyframes muncul { from { opacity: 0; transform: translateY(16px) scale(.98) } }
header[data-testid=stHeader] { display: none }
.stApp { background: var(--latar); color: var(--teks) }
.stApp, .stApp p, .stApp input, .stApp button, .stApp h1, .stApp h3 {
  font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Inter, sans-serif;
}
.block-container { max-width: 700px; padding: 5rem 1rem 3rem }
.judul { text-align: center; animation: muncul .7s var(--halus) both }
.judul h1 {
  font-family: "Playfair Display", Georgia, "Times New Roman", serif;
  font-size: clamp(2.2rem, 7vw, 3.2rem);
  font-weight: 600;
  letter-spacing: .01em;
  padding: 0;
  color: var(--teks);
}
.judul p { font-size: .85rem; letter-spacing: .22em; text-transform: uppercase }
.judul::after {
  content: "";
  display: block;
  width: 70px;
  height: 1px;
  margin: 0 auto 18px;
  background: linear-gradient(90deg, transparent, var(--aksen), transparent);
}
.stApp p, .stApp label, .stApp h3, .stApp summary { color: var(--teks) }
[data-testid=stCaptionContainer] { opacity: 1 !important }
[data-testid=stCaptionContainer] p { color: var(--redup) !important }
[class*=st-key-kartu] {
  background: var(--kartu);
  border: 1px solid var(--garis);
  border-radius: 24px;
  padding: 26px;
  box-shadow: 0 10px 40px #00000012;
  animation: muncul .7s .1s var(--halus) both;
}
button {
  border-radius: 980px !important;
  transition: transform .25s var(--pantul), box-shadow .25s, background .25s, filter .2s !important;
}
button:hover { transform: scale(1.02) }
button:active { transform: scale(.96) }
button[kind^=secondary] {
  background: var(--isi) !important;
  border: 0 !important;
  color: var(--aksen) !important;
}
button[kind^=secondary] p { color: var(--aksen) }
button[kind^=primary] {
  position: relative;
  overflow: hidden;
  background: linear-gradient(135deg, var(--tombol1), var(--tombol2)) !important;
  border: 0 !important;
  box-shadow: 0 6px 18px #00000033;
}
button[kind^=primary] p { color: var(--tombol) !important; letter-spacing: .04em; font-weight: 600 }
button[kind^=primary]:hover { filter: brightness(1.08) }
[data-testid=stForm] { border: 0; padding: 0 }
[data-testid=stTextInputRootElement], [data-testid=stNumberInputContainer] {
  background: var(--isi) !important;
  border: 2px solid transparent !important;
  border-radius: 14px !important;
  transition: border-color .25s, box-shadow .25s, transform .25s;
}
[data-testid=stTextInputRootElement] div,
[data-testid=stNumberInputContainer] div,
[data-testid=stNumberInputContainer] button {
  background: transparent !important;
}
[data-testid=stTextInputRootElement]:focus-within {
  border-color: var(--aksen) !important;
  box-shadow: 0 0 0 4px #8e8e933d;
  transform: scale(1.04);
}
.stApp input { color: var(--teks) !important; background: transparent !important }
.stApp input::placeholder { color: var(--redup) !important; -webkit-text-fill-color: var(--redup) }
[data-testid=stForm] input {
  text-align: center;
  font-size: 1.2rem;
  font-weight: 500;
  padding: .8rem .2rem;
}
@media (max-width:480px) {
  [data-testid=stForm] input { font-size: .8rem; padding: .8rem 0 }
  [data-testid=stForm] [data-testid=stHorizontalBlock] { gap: .25rem }
  [class*=st-key-kasus] button { padding-left: 4px; padding-right: 4px }
  [class*=st-key-kasus] button p { font-size: .8rem }
}
[data-testid=InputInstructions] { display: none }
[data-testid=stNumberInput] button, [data-testid=stNumberInput] button svg {
  color: var(--aksen) !important;
}
[data-testid=stHorizontalBlock] { flex-wrap: nowrap !important; gap: .5rem }
[data-testid=stColumn] { min-width: 0 !important }
[data-testid=stAlertContainer] {
  background: var(--isi);
  border-radius: 16px;
  animation: muncul .5s var(--halus) both;
}
.stApp [data-testid=stAlert] p { font-weight: 600 }
.langkah {
  background: var(--isi);
  color: var(--teks);
  border-radius: 18px;
  padding: 14px;
  margin-bottom: 12px;
  content-visibility: auto;
  contain-intrinsic-size: auto 190px;
}
.langkah p { margin: 0 }
.stApp .langkah .alasan { color: var(--redup); font-size: .9rem; margin-top: 4px }
.langkah .hasil { font-size: clamp(.74rem, 3.3vw, 1.05rem) }
.langkah .kurung { gap: 10px clamp(6px, 2.6vw, 22px) }
.kurung .pisah { border-left: 2px solid var(--redup); padding-left: 6px }
[data-testid=stExpander] details { border: 0; border-radius: 16px; background: var(--isi) }
[data-testid=stExpander] summary { background: transparent !important }
[data-testid=stExpander] div:has(>[data-testid=stElementToolbarButton]) {
  background: var(--isi) !important;
}
[data-testid=stElementToolbarButton] button { color: var(--teks) !important }
[data-testid=stCode] pre, [data-testid=stCode] code {
  background: var(--latar) !important;
  color: var(--teks) !important;
}
.hasil {
  display: flex;
  align-items: center;
  justify-content: safe center;
  gap: 12px;
  overflow-x: auto;
  padding: 10px 0;
  color: var(--teks);
  font-size: clamp(.95rem, 4vw, 1.2rem);
}
.hasil b { font-weight: 500 }
.hasil sup { position: relative; top: -.55em; font-size: .65em; vertical-align: baseline }
.kurung {
  display: grid;
  gap: 12px clamp(12px, 5vw, 28px);
  padding: 8px 12px;
  text-align: center;
  border-radius: 12px;
  border: solid var(--teks);
  border-width: 0 2px;
}

/* latar warna yang gerak pelan */
.stApp::before {
  content: "";
  position: fixed;
  inset: -8%;
  z-index: 0;
  pointer-events: none;
  animation: apung 9s ease-in-out infinite alternate;
  background: radial-gradient(ellipse at 17% 22%, var(--w1) 0, transparent 32%),
    radial-gradient(ellipse at 84% 20%, var(--w2) 0, transparent 32%),
    radial-gradient(ellipse at 82% 80%, var(--w3) 0, transparent 34%),
    radial-gradient(ellipse at 18% 82%, var(--w4) 0, transparent 32%);
}
[data-testid=stAppViewContainer] { position: relative; z-index: 1; background: transparent }

/* kartu geser sesuai arah tab, data-geser diisi di skrip.py */
@keyframes dariKanan { from { opacity: 0; transform: translateX(56px) } }
@keyframes dariKiri { from { opacity: 0; transform: translateX(-56px) } }
html[data-geser=kanan] [class*=st-key-kartu] { animation: dariKanan .5s var(--geser) both }
html[data-geser=kiri] [class*=st-key-kartu] { animation: dariKiri .5s var(--geser) both }
[data-testid=stMain] { overflow-x: hidden }
.st-key-beranda { position: absolute; height: 0; overflow: hidden }
[data-testid=stTabs] [role=tablist] {
  background: var(--seg);
  border-radius: 14px;
  padding: 4px;
  gap: 4px;
}
[data-testid=stTabs] [role=tablist]::before, [data-testid=stTabs] [role=tablist]::after {
  display: none;
}
[data-testid=stTab] {
  flex: 1 1 0;
  justify-content: center;
  height: 42px;
  padding: 0 2px;
  isolation: isolate;
  border-radius: 11px;
}
[data-testid=stTab] p {
  font-size: clamp(.72rem, 3vw, .98rem);
  font-weight: 500;
  color: var(--teks) !important;
}
[data-testid=stTabs] .react-aria-SelectionIndicator {
  inset: 0 !important;
  height: 100% !important;
  z-index: -1;
  background: var(--aktif) !important;
  border-radius: 11px;
  box-shadow: 0 2px 10px #00000030;
  transition: translate .5s var(--geser), width .5s var(--geser);
}
[data-testid=stTabPanel] { padding-top: 1rem }
[data-stale=true] { opacity: 1 !important; transition: none !important }
@keyframes apung {
  from { transform: translate(-8%, -6%) scale(1.15) }
  to { transform: translate(8%, 6%) scale(1.3) }
}
@keyframes masuk { from { opacity: 0; transform: translateY(80px) scale(.86) } }
@keyframes naikKuat { from { opacity: 0; transform: translateY(60px) scale(.9) } }
@keyframes bukti {
  0% { opacity: 0; transform: translateX(-48px) }
  55% { opacity: 1; transform: none; background: #0a84ff40 }
  to { background: transparent }
}
@keyframes kilau {
  0%, 65% { transform: translateX(-110%) }
  90%, to { transform: translateX(110%) }
}
button[kind^=primary]::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  transform: translateX(-110%);
  animation: kilau 4s ease-in-out infinite;
  background: linear-gradient(105deg, transparent 30%, #ffffff80 50%, transparent 70%);
}
.bukti>* { animation: bukti .9s var(--halus) backwards; border-radius: 8px }
@supports (animation-timeline:view()) {
  .langkah:not(.bukti), #beranda .deret div {
    animation: masuk linear both;
    animation-timeline: view();
    animation-range: entry 0% entry 95%;
  }
}
@media (prefers-reduced-motion:reduce) {
  *, ::before, ::after { animation: none !important; transition: none !important }
}

/* tombol tema dan beranda, elemennya dibuat di skrip.py */
#tombol-tema {
  position: fixed;
  top: 8px;
  right: max(8px, calc(50% - 572px));
  z-index: 999999;
  width: 44px;
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  border: 0;
  background: transparent;
  color: var(--teks);
  opacity: .8;
}
#tombol-tema:hover { opacity: 1 }
#beranda {
  position: fixed;
  inset: 0;
  z-index: 999998;
  overflow-y: auto;
  overflow-x: hidden;
  scrollbar-width: none;
  color: var(--teks);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif;
  transition: opacity .5s, transform .5s, visibility .5s;
  background: radial-gradient(ellipse at 10% 20%, var(--w1), transparent 40%),
    radial-gradient(ellipse at 90% 8%, var(--w2), transparent 38%),
    radial-gradient(ellipse at 85% 85%, var(--w3), transparent 40%),
    radial-gradient(ellipse at 12% 90%, var(--w4), transparent 36%),
    var(--latar);
}
#beranda.tutup { opacity: 0; transform: scale(1.04); visibility: hidden }
#beranda * { box-sizing: border-box }
#beranda button {
  font: inherit;
  color: var(--teks);
  border: 1px solid var(--garis);
  background: var(--kartu);
  border-radius: 980px;
}
#beranda nav, #bilah {
  height: 60px;
  background: var(--kaca);
  border-bottom: 1px solid var(--garis);
  -webkit-backdrop-filter: saturate(180%) blur(20px);
  backdrop-filter: saturate(180%) blur(20px);
}
#beranda nav {
  position: sticky;
  top: 0;
  z-index: 3;
  display: flex;
  align-items: center;
  padding: 0 max(56px, calc(50% - 524px)) 0 max(16px, calc(50% - 560px));
}
#beranda .merek {
  font-size: 1.35rem;
  font-weight: 600;
  letter-spacing: -.01em;
  margin-right: auto;
  white-space: nowrap;
}
#beranda .logo {
  display: inline-block;
  vertical-align: -5px;
  width: 26px;
  height: 26px;
  margin-right: 9px;
  fill: none;
  stroke: var(--teks);
  stroke-width: 4;
  stroke-linecap: round;
  stroke-linejoin: round;
}
#beranda .logo circle { fill: var(--tautan); stroke: none }
#beranda .hero {
  position: relative;
  max-width: 1180px;
  margin: 0 auto;
  min-height: calc(100vh - 60px);
  display: flex;
  align-items: center;
  padding: 32px 24px;
}
#beranda .teks { position: relative; z-index: 2; max-width: 500px }
#beranda .cap {
  display: inline-block;
  border: 1px solid var(--garis);
  background: var(--isi);
  border-radius: 980px;
  padding: 6px 12px;
  font-size: .7rem;
  letter-spacing: .08em;
  color: var(--redup);
}
#beranda h1 {
  font: 600 clamp(2.6rem, 9vw, 4.2rem)/1.05 "Playfair Display", Georgia, serif;
  margin: 18px 0 12px;
}
#beranda .semboyan {
  font-weight: 700;
  letter-spacing: .12em;
  text-transform: uppercase;
  font-size: .85rem;
  color: #0a84ff;
}
#beranda p { color: var(--redup); line-height: 1.6; margin: 10px 0 }
#beranda .mulai {
  margin-top: 14px;
  padding: 14px 28px;
  font-weight: 600;
  border: 0;
  color: var(--tombol);
  background: linear-gradient(135deg, var(--tombol1), var(--tombol2));
  box-shadow: 0 8px 28px #0a84ff55;
  transition: transform .25s;
}
#beranda .mulai:hover { transform: translateY(-2px) }
#beranda .pil { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 22px }
#beranda .pil button { padding: 6px 14px; font-size: .8rem }
#beranda:not(.tutup) .teks>* { animation: naikKuat 1s var(--halus) backwards }
#beranda .teks>:nth-child(2) { animation-delay: .14s }
#beranda .teks>:nth-child(3) { animation-delay: .28s }
#beranda .teks>:nth-child(4) { animation-delay: .42s }
#beranda .teks>:nth-child(5) { animation-delay: .56s }
#beranda .teks>:nth-child(6) { animation-delay: .7s }
#beranda .panggung {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 46%;
  right: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  pointer-events: none;
  animation: naikKuat 1.2s .3s var(--halus) backwards;
}
#beranda .besar {
  display: grid;
  grid-template-columns: repeat(3, 1.35em);
  padding: .1em .25em;
  text-align: center;
  font: 600 clamp(4.5rem, 9.5vw, 8.5rem)/1.3 "Playfair Display", Georgia, serif;
  font-variant-numeric: lining-nums tabular-nums;
  border-radius: 28px;
  border: solid var(--redup);
  border-width: 0 5px;
}
#beranda .besar span { opacity: .22; transition: opacity .8s, color .8s }
#beranda .besar .baris { opacity: .6 }
#beranda .besar .pivot { opacity: 1; color: #0a84ff }
#beranda .besar .ganti { animation: gantiAngka .7s var(--halus) }
#beranda .operasi { min-height: 1.6em; margin-top: 22px; font-size: 1.05rem; color: var(--redup) }
@keyframes gantiAngka { from { opacity: 0; transform: translateY(-.35em) } }
#beranda section { max-width: 1180px; margin: 0 auto; padding: 40px 24px }
#beranda h2 { font: 600 1.8rem Georgia, serif; margin: 0 0 16px }
#beranda .deret {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 14px;
}
#beranda .deret div {
  background: var(--kartu);
  border: 1px solid var(--garis);
  border-radius: 20px;
  padding: 18px;
}
#beranda .deret p { margin: 6px 0 0; font-size: .9rem }
#bilah {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 999996;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--teks);
  font-size: 1.3rem;
  font-weight: 600;
  letter-spacing: -.01em;
}
#tombol-beranda {
  position: fixed;
  top: 8px;
  left: max(8px, calc(50% - 568px));
  z-index: 999997;
  height: 44px;
  padding: 0 8px;
  border: 0;
  background: transparent;
  color: var(--tautan);
  font-size: 1.1rem;
}
#tombol-beranda::before {
  content: "";
  display: inline-block;
  width: 8px;
  height: 8px;
  margin: 0 5px 1px 2px;
  border: solid;
  border-width: 0 0 2px 2px;
  transform: rotate(45deg);
}
@media (max-width:1080px) {
  #beranda .hero { display: block; min-height: 0; padding: 48px 24px }
  #beranda .panggung { position: static; margin: 48px 0 8px }
}
@media (max-width:760px) {
  #beranda nav { padding: 0 50px 0 12px }
  #beranda .merek, #bilah { font-size: clamp(1rem, 4.8vw, 1.2rem) }
  #beranda .logo { margin-right: 8px }
  #tombol-beranda { font-size: 1rem }
  #beranda .hero { padding: 24px 18px }
  #beranda .panggung { margin-top: 36px }
  #beranda .besar { font-size: clamp(3.2rem, 17vw, 5rem); border-width: 0 4px }
  #beranda .operasi { margin-top: 14px }
}
</style>"""

GAYA_GELAP = """<style>
html.gelap {
  --latar: #0a0a0b; --kartu: #161618e6; --isi: #232326; --teks: #f5f5f7;
  --redup: #98989d; --garis: #ffffff24; --seg: #161618; --aktif: #3a3a3e;
  --aksen: #e5e5ea; --tombol1: #c7c7cc; --tombol2: #ffffff;
  --tombol: #0a0a0b; --w1: #0a84ff55; --w2: #bf5af24a; --w3: #ff375f38;
  --w4: #ff9f0a2e; --kaca: #161617b8; --tautan: #2997ff;
}
</style>"""

JUDUL = '<div class="judul"><h1>Hitung Matriks</h1><p>Pilih operasi, isi angka, selesai.</p></div>'

PEMUTAR_CSS = """
.bingkai {
  background: var(--isi);
  border-radius: 18px;
  padding: 16px;
  color: var(--teks);
  text-align: center;
}
.ket { font-weight: 600; margin-bottom: 4px }
.alasan {
  min-height: 4.2em;
  color: var(--redup);
  font-size: .9rem;
  line-height: 1.4;
  margin-bottom: 8px;
}
.layar { overflow-x: auto; padding: 4px 0 }
.matriks {
  display: inline-block;
  border-radius: 10px;
  padding: 4px 6px;
  border: solid var(--teks);
  border-width: 0 2px;
}
.baris {
  display: flex;
  gap: 2px;
  padding: 3px;
  border-radius: 10px;
  transition: background .3s, box-shadow .3s;
}
.baris span {
  min-width: 2.1em;
  padding: 6px 2px;
  font-size: clamp(.74rem, 3.3vw, 1rem);
  font-variant-numeric: tabular-nums;
}
.baris span.pisah { border-left: 2px solid var(--redup) }
.baris.aktif { background: #0a84ff33; box-shadow: 0 0 0 2px #0a84ff }
.tombol { display: flex; gap: 8px; margin-top: 12px }
button {
  flex: 1;
  border: 0;
  border-radius: 980px;
  padding: 10px 4px;
  font: inherit;
  cursor: pointer;
  background: var(--kartu);
  color: var(--teks);
  transition: transform .2s;
}
button:active { transform: scale(.95) }
button:disabled { opacity: .4; cursor: default }
.utama { background: var(--tombol1); color: var(--tombol); font-weight: 600 }
.nomor { color: var(--redup); font-size: .8rem; margin-top: 8px }
.jalur {
  height: 4px;
  margin-top: 12px;
  border-radius: 4px;
  overflow: hidden;
  background: var(--garis);
}
.jalur div {
  height: 100%;
  background: #0a84ff;
  transform: scaleX(0);
  transform-origin: left;
  transition: transform .8s var(--geser);
}
@media (prefers-reduced-motion:reduce) {
  * { transition: none !important }
}
"""

GRAFIK_CSS = """
.grafik {
  background: var(--isi);
  color: var(--teks);
  border-radius: 18px;
  padding: 14px;
  line-height: 1.6;
}
p { margin: 0 }
.redup { color: var(--redup); font-size: .9rem }
i {
  display: inline-block;
  width: 18px;
  height: 4px;
  margin-right: 8px;
  border-radius: 2px;
  vertical-align: middle;
}
svg {
  display: block;
  width: 100%;
  max-width: 420px;
  margin: 0 auto 10px;
  border: 1px solid var(--garis);
  border-radius: 14px;
  background: var(--latar);
  box-sizing: border-box;
}
.kisi { stroke: var(--redup); stroke-width: 1; opacity: .22 }
.sumbu { stroke: var(--teks); stroke-width: 1.5; opacity: .6 }
text {
  fill: var(--redup);
  font-size: 10px;
  stroke: var(--latar);
  stroke-width: 3;
  paint-order: stroke;
}
.titik { fill: var(--teks); font-size: 14px; font-weight: 700 }
circle { fill: #ff375f; stroke: var(--latar); stroke-width: 2 }
"""

IKON_TAB = """<svg viewBox="0 0 48 48"><rect width="48" height="48" rx="11" fill="#fff"/>
  <path d="M16 9h-6v30h6M32 9h6v30h-6" fill="none" stroke="#1d1d1f" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <g fill="#0071e3"><circle cx="17.5" cy="16.5" r="3.4"/><circle cx="24" cy="24" r="3.4"/><circle cx="30.5" cy="31.5" r="3.4"/></g></svg>"""
