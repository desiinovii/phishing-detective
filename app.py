import streamlit as st

st.set_page_config(page_title="Phishing Detective", page_icon="🛡️")
st.title("🛡️ Phishing Detective")
st.subheader("Kelompok K04")
st.write("Web ini sedang dalam pengembangan.")
import os
import html
import base64
from datetime import datetime
import streamlit as st

# =====================================
# KONFIGURASI WEBSITE
# =====================================

st.set_page_config(
    page_title="Phishing Detective",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_COVER = os.path.join(FOLDER, "cover.png")
FILE_LOG = os.path.join(FOLDER, "log_deteksi.txt")

# =====================================
# LOGIKA INTI: indikator, pesan simulasi, aturan skor, log
# Semua pesan adalah SIMULASI, domain sengaja fiktif (.example)
# =====================================

INDIKATOR = [
    {"judul": "Bahasa mendesak atau mengancam",
     "penjelasan": "Pesan memaksa kamu bertindak cepat, misalnya akun akan diblokir dalam 1 jam, supaya kamu tidak sempat berpikir dan memeriksa."},
    {"judul": "Tautan mencurigakan",
     "penjelasan": "Alamat tautan tidak sesuai dengan nama lembaga resmi, memakai ejaan yang mirip, atau disamarkan dengan penyingkat URL."},
    {"judul": "Lampiran tidak terduga",
     "penjelasan": "Ada file yang tidak kamu minta, terutama berformat .zip, .exe, .apk, atau dokumen yang meminta mengaktifkan macro."},
    {"judul": "Meminta informasi sensitif",
     "penjelasan": "Pesan meminta password, kode OTP, PIN, nomor kartu, atau data pribadi. Lembaga resmi tidak meminta data ini lewat pesan."},
    {"judul": "Mengatasnamakan lembaga atau orang penting",
     "penjelasan": "Pengirim mengaku dari kampus, bank, atau instansi, tetapi alamat pengirim memakai email gratis atau domain yang tidak resmi."},
]

PESAN_SIMULASI = {
    "P1": {"label": "Email akun kampus", "jenis": "Email",
           "pengirim": "admin.akademik.kampus@mail-gratis.example",
           "subjek": "[PENTING] Akun Anda akan dinonaktifkan hari ini",
           "isi": "Yth. Mahasiswa, sistem kami mendeteksi aktivitas tidak biasa pada akun Anda. Akun akan DINONAKTIFKAN dalam 2 jam jika tidak diverifikasi. Segera login melalui tautan berikut dan masukkan username serta password Anda: http://portal-kampus-verifikasi.example/login",
           "lampiran": ""},
    "P2": {"label": "Chat hadiah undian", "jenis": "Chat (WhatsApp)",
           "pengirim": "+62 812-0000-0000 (nomor tidak dikenal)", "subjek": "",
           "isi": "Selamat! Nomor Anda terpilih sebagai pemenang undian Rp10.000.000 dari Bank Sejahtera. Untuk pencairan, kirimkan kode OTP yang masuk ke HP Anda dan buka file formulir terlampir. Batas klaim hari ini pukul 17.00.",
           "lampiran": "Formulir_Klaim_Hadiah.apk"},
    "P3": {"label": "Email tagihan dengan lampiran", "jenis": "Email",
           "pengirim": "billing@layanan-pembayaran.example",
           "subjek": "Invoice pembayaran #88213",
           "isi": "Halo, terlampir invoice pembayaran Anda bulan ini. Silakan buka file untuk melihat rinciannya. Jika dokumen tidak tampil, aktifkan fitur Enable Content atau macro.",
           "lampiran": "Invoice_88213.zip"},
    "P4": {"label": "Pengumuman jadwal kuliah", "jenis": "Email",
           "pengirim": "akademik@kampus.example",
           "subjek": "Perubahan jadwal kuliah minggu depan",
           "isi": "Kepada mahasiswa Kelas A, jadwal kuliah Algoritma dan Pemrograman minggu depan dipindah ke hari Kamis pukul 19.00 di ruang yang sama. Informasi lengkap dapat dilihat di portal akademik seperti biasa.",
           "lampiran": ""},
}

KATEGORI = {
    "aman": {"nama": "Risiko rendah",
             "umpan_balik": "Sedikit atau tidak ada indikator phishing yang kamu temukan. Tetap teliti, karena pesan phishing yang rapi bisa terlihat normal.",
             "tindakan": ["Tetap periksa alamat pengirim dan tautan sebelum mengeklik.",
                          "Jika ragu, buka situs resmi dengan mengetik alamatnya sendiri."]},
    "periksa": {"nama": "Perlu diperiksa",
                "umpan_balik": "Ada beberapa ciri yang mencurigakan. Jangan langsung menindaklanjuti pesan ini sebelum memastikan keasliannya.",
                "tindakan": ["Jangan klik tautan atau buka lampiran dulu.",
                             "Verifikasi ke pihak terkait lewat kanal resmi, bukan lewat kontak di pesan.",
                             "Tanyakan ke teman, dosen, atau bagian IT kampus jika ragu."]},
    "waspada": {"nama": "Waspada phishing",
                "umpan_balik": "Banyak indikator phishing ditemukan. Pesan ini sangat mungkin merupakan upaya penipuan.",
                "tindakan": ["Jangan klik tautan, buka lampiran, atau membalas pesan.",
                             "Jangan pernah memberikan password, OTP, atau PIN.",
                             "Laporkan ke bagian IT kampus atau pihak yang diatasnamakan.",
                             "Blokir pengirim lalu hapus pesannya."]},
}


def hitung_skor(jumlah_indikator):
    """0-1 indikator: Risiko rendah, 2-3: Perlu diperiksa, 4-5: Waspada phishing."""
    if jumlah_indikator >= 4:
        return 3, "waspada"
    if jumlah_indikator >= 2:
        return 2, "periksa"
    if jumlah_indikator == 1:
        return 1, "aman"
    return 0, "aman"


def tulis_log(id_pesan, skor, nama_kategori, waktu):
    """Tambahkan satu baris hasil ke file log. True jika berhasil."""
    try:
        with open(FILE_LOG, "a", encoding="utf-8") as f:
            f.write(f"{waktu} | {id_pesan} | skor {skor}/3 | {nama_kategori}\n")
        return True
    except OSError:
        return False


# =====================================
# SESSION STATE
# =====================================

if "halaman" not in st.session_state:
    st.session_state.halaman = "home"

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []


# =====================================
# HELPER
# Semua baris HTML dirapatkan ke kiri dan baris kosong dibuang.
# Badan halaman ditampilkan dengan st.html (tanpa Markdown), jadi HTML
# tidak akan pernah berubah jadi teks kode. Jika versi Streamlit terlalu
# lama dan belum punya st.html, otomatis memakai st.markdown.
# =====================================

def _bersih(kode):
    return "\n".join(b.strip() for b in kode.splitlines() if b.strip())


def tampil_css(kode):
    st.markdown(_bersih(kode), unsafe_allow_html=True)


def tampil_html(kode):
    bersih = _bersih(kode)
    if hasattr(st, "html"):
        st.html(bersih)
    else:
        st.markdown(bersih, unsafe_allow_html=True)


def pindah(nama_halaman):
    st.session_state.halaman = nama_halaman
    st.rerun()


def gambar_b64(nama_file):
    """Baca gambar di folder app.py jadi data URI. Kosong kalau file tidak ada."""
    path = os.path.join(FOLDER, nama_file)
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


# =====================================
# WARNA DAN IKON TIAP KATEGORI (hanya tampilan)
# =====================================

KATEGORI_UI = {
    "aman":    ("#3CCB8B", "✅"),
    "periksa": ("#F2B84B", "🔎"),
    "waspada": ("#F28C3C", "⚠️"),
}


# =====================================
# DESAIN WEBSITE
# =====================================

tampil_css("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0A1628;
    --surface: #10233F;
    --surface-2: #152C4D;
    --line: #24416B;
    --text: #EAF0F9;
    --muted: #9FB2CC;
    --primary: #2F7BFF;
    --primary-hover: #5A98FF;
    --accent: #F2B84B;
}

.stApp {
    background:
        radial-gradient(1100px 480px at 50% -8%, #163766 0%, rgba(10,22,40,0) 62%),
        var(--bg);
    color: var(--text);
}
.stApp, .stMarkdown, p, h1, h2, h3, h4, label, button, textarea, input {
    font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif;
}
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }

.block-container {
    padding-top: 1.6rem;
    padding-bottom: 3rem;
    max-width: 1080px;
}
h1, h2, h3, p, label { color: var(--text); }

/* ---------- Tombol ---------- */
.stButton button {
    border-radius: 12px;
    padding: 12px 22px;
    font-weight: 600;
    transition: background 0.2s, border-color 0.2s;
}
.stButton button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"] {
    background: var(--primary);
    color: #fff;
    border: 1px solid var(--primary);
}
.stButton button[kind="primary"]:hover,
.stButton button[data-testid="stBaseButton-primary"]:hover {
    background: var(--primary-hover);
    border-color: var(--primary-hover);
    color: #fff;
}
.stButton button[kind="secondary"],
.stButton button[data-testid="stBaseButton-secondary"] {
    background: transparent;
    color: var(--text);
    border: 1px solid var(--line);
}
.stButton button[kind="secondary"]:hover,
.stButton button[data-testid="stBaseButton-secondary"]:hover {
    background: var(--surface-2);
    border-color: var(--primary-hover);
    color: #fff;
}
.stButton button:focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
}

/* ---------- Tombol mulai berdenyut ---------- */
@keyframes denyut {
    0%   { box-shadow: 0 0 0 0 rgba(47, 123, 255, 0.55); }
    70%  { box-shadow: 0 0 0 16px rgba(47, 123, 255, 0); }
    100% { box-shadow: 0 0 0 0 rgba(47, 123, 255, 0); }
}
.st-key-btn_mulai button {
    animation: denyut 2.2s infinite;
    font-size: 17px;
    padding: 16px 24px;
}
@media (prefers-reduced-motion: reduce) {
    .st-key-btn_mulai button { animation: none; }
}

/* ---------- Cover ---------- */
[data-testid="stImage"] img {
    border-radius: 20px;
    border: 1px solid var(--line);
    box-shadow: 0 18px 50px rgba(0, 0, 0, 0.35);
}

/* ---------- Kartu ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface);
    border: 1px solid var(--line) !important;
    border-radius: 16px;
}
.kartu {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 20px 22px;
}
.chip {
    width: 44px; height: 44px;
    border-radius: 12px;
    display: flex; align-items: center; justify-content: center;
    font-size: 22px;
    background: rgba(47, 123, 255, 0.16);
    border: 1px solid rgba(47, 123, 255, 0.35);
    margin-bottom: 12px;
}
.chip.amber {
    background: rgba(242, 184, 75, 0.14);
    border-color: rgba(242, 184, 75, 0.4);
}
.k-judul { font-size: 17px; font-weight: 700; color: var(--text); margin-bottom: 4px; }
.k-desk  { font-size: 14px; color: var(--muted); line-height: 1.55; margin-bottom: 6px; }
.label-kecil { font-size: 14px; font-weight: 700; color: var(--text); margin: 6px 0 10px 0; }

/* ---------- Hero ---------- */
.hero { text-align: center; padding: 34px 10px 8px 10px; }
.hero h1 {
    font-size: 40px; font-weight: 800; letter-spacing: -0.5px;
    margin: 0 0 10px 0; color: #fff;
}
.hero p {
    font-size: 17px; color: var(--muted); line-height: 1.65;
    max-width: 560px; margin: 0 auto;
}
.fitur-grid {
    display: grid; grid-template-columns: repeat(3, 1fr);
    gap: 14px; margin-top: 26px;
}

/* ---------- Identitas kampus (mengikuti cover proposal) ---------- */
.identitas {
    margin-top: 30px;
    background: #FFFFFF;
    border-radius: 18px;
    padding: 22px 26px;
    display: flex; align-items: center; justify-content: center; gap: 26px;
    flex-wrap: wrap;
}
.identitas img { height: 84px; width: auto; }
.identitas .teks { color: #1F3864; text-align: left; line-height: 1.5; }
.identitas .teks .besar { font-size: 16px; font-weight: 800; color: #1F3864; }
.identitas .teks .kecil { font-size: 13px; color: #3B5B86; }

/* ---------- Header halaman dalam ---------- */
.topbar {
    display: flex; align-items: center; gap: 12px;
    padding-bottom: 14px; margin-bottom: 22px;
    border-bottom: 1px solid var(--line);
}
.topbar .merek { font-weight: 700; font-size: 15px; color: var(--text); }
.topbar .sub   { font-size: 13px; color: var(--muted); }
.judul-halaman { font-size: 28px; font-weight: 800; letter-spacing: -0.3px; margin: 0 0 6px 0; color: #fff; }
.sub-halaman   { font-size: 15px; color: var(--muted); margin: 0 0 22px 0; }

/* ---------- Statistik ---------- */
.stat-grid {
    display: grid; grid-template-columns: repeat(4, 1fr);
    gap: 14px; margin: 6px 0 22px 0;
}
.stat {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 16px 18px;
}
.stat .angka { font-size: 28px; font-weight: 800; color: #fff; line-height: 1.1; }
.stat .label { font-size: 13px; color: var(--muted); margin-top: 4px; }

/* ---------- Pesan simulasi ---------- */
.pesan-box {
    background: #0D1C33;
    border: 1px dashed var(--line);
    border-radius: 16px;
    padding: 18px 20px;
    margin: 6px 0 18px 0;
}
.pesan-meta { font-size: 13px; color: var(--muted); margin-bottom: 10px; line-height: 1.7; }
.pesan-meta b { color: var(--text); }
.pesan-isi {
    font-size: 16px; color: var(--text); line-height: 1.65;
    background: var(--surface); border: 1px solid var(--line);
    border-radius: 12px; padding: 14px 16px;
}
.lampiran {
    display: inline-block; margin-top: 10px;
    font-size: 13px; color: var(--text);
    background: var(--surface-2); border: 1px solid var(--line);
    border-radius: 8px; padding: 6px 12px;
}
.simulasi-tag {
    display: inline-block; font-size: 12px; font-weight: 700;
    color: var(--accent); background: rgba(242,184,75,.12);
    border: 1px solid rgba(242,184,75,.4);
    border-radius: 999px; padding: 3px 10px; margin-bottom: 10px;
}

/* ---------- Hasil ---------- */
.hasil {
    display: flex; align-items: center; gap: 16px;
    background: var(--surface);
    border: 1px solid var(--line);
    border-left-width: 6px;
    border-radius: 16px;
    padding: 20px 22px;
    margin-top: 18px;
}
.hasil .ikon { font-size: 34px; }
.hasil .status { font-size: 20px; font-weight: 800; }
.hasil .skor { font-size: 14px; color: var(--muted); margin-top: 2px; }
.segmen { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 14px 0 6px 0; }
.segmen div { height: 10px; border-radius: 999px; background: #0D1C33; border: 1px solid var(--line); }
.skala { display: flex; justify-content: space-between; font-size: 12px; color: #6F86A6; }
.temuan {
    background: var(--surface-2);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 12px 16px;
    margin-bottom: 8px;
    font-size: 14px; color: var(--text);
}
.temuan .t-judul { font-weight: 700; margin-bottom: 3px; }
.temuan .t-desk { color: var(--muted); line-height: 1.55; }
.saran {
    border-radius: 16px; padding: 18px 22px; margin-top: 18px;
    border: 1px solid var(--line); background: var(--surface);
}
.saran ul { margin: 8px 0 0 0; padding-left: 20px; color: var(--muted); line-height: 1.8; font-size: 14px; }
.catatan { font-size: 13px; color: var(--muted); margin-top: 14px; line-height: 1.6; }

/* ---------- Panduan ---------- */
.panduan-grid {
    display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px;
}
.aman-box {
    background: rgba(60, 203, 139, 0.08);
    border: 1px solid rgba(60, 203, 139, 0.35);
    border-radius: 16px;
    padding: 18px 22px; margin-top: 18px;
}
.aman-box .k-judul { color: #3CCB8B; }

[data-testid="stExpander"] {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 14px;
}

@media (max-width: 760px) {
    .fitur-grid, .stat-grid, .panduan-grid { grid-template-columns: 1fr; }
    .hero h1 { font-size: 30px; }
}
</style>
""")


# =====================================
# KOMPONEN TAMPILAN
# =====================================

def header_halaman(judul, subjudul):
    tampil_html(f"""
    <div class="topbar">
    <div class="chip amber" style="margin:0; width:38px; height:38px; font-size:19px;">🛡️</div>
    <div>
    <div class="merek">Phishing Detective</div>
    <div class="sub">Kelompok ROFADEVER</div>
    </div>
    </div>
    <div class="judul-halaman">{judul}</div>
    <div class="sub-halaman">{subjudul}</div>
    """)


def kartu_menu(ikon, judul, deskripsi, label, tujuan, kunci):
    with st.container(border=True):
        tampil_html(f"""
        <div class="chip">{ikon}</div>
        <div class="k-judul">{judul}</div>
        <div class="k-desk">{deskripsi}</div>
        """)
        if st.button(label, key=kunci, width="stretch"):
            pindah(tujuan)


def tombol_kembali():
    st.write("")
    if st.button("← Kembali ke dashboard", key="kembali_dashboard"):
        pindah("dashboard")


# =====================================
# HALAMAN 1: COVER
# =====================================

if st.session_state.halaman == "home":

    if os.path.exists(FILE_COVER):
        st.image(FILE_COVER, width="stretch")
    else:
        st.warning(
            "File cover.png tidak ditemukan. Letakkan cover.png "
            "di folder yang sama dengan app.py."
        )

    tampil_html("""
    <div class="hero">
    <h1>Selamat datang di Phishing Detective</h1>
    <p>
    Kenali, periksa, dan waspadai pesan phishing.
    Lindungi dirimu dari ancaman digital.
    </p>
    </div>
    """)

    st.write("")
    kiri, tengah, kanan = st.columns([1, 1.2, 1])
    with tengah:
        if st.button("🛡️ Mulai deteksi", key="btn_mulai", type="primary", width="stretch"):
            pindah("dashboard")

    tampil_html("""
    <div class="fitur-grid">
    <div class="kartu">
    <div class="chip">💬</div>
    <div class="k-judul">Pesan simulasi</div>
    <div class="k-desk">Menampilkan contoh email atau chat simulasi yang aman dan tidak menggunakan data asli.</div>
    </div>
    <div class="kartu">
    <div class="chip">☑️</div>
    <div class="k-judul">Pemeriksaan indikator</div>
    <div class="k-desk">Memungkinkan pengguna memilih ciri-ciri phishing yang ditemukan, misalnya bahasa mendesak, tautan mencurigakan, atau permintaan informasi sensitif.</div>
    </div>
    <div class="kartu">
    <div class="chip">📊</div>
    <div class="k-judul">Skor dan feedback</div>
    <div class="k-desk">Aplikasi menampilkan skor risiko, indikator yang terpilih, dan rekomendasi tindakan aman.</div>
    </div>
    </div>
    """)

    logo_poli = gambar_b64("logo_polibatam.png")
    logo_rks = gambar_b64("logo_rks.png")
    img_poli = f'<img src="{logo_poli}" alt="Politeknik Negeri Batam">' if logo_poli else ""
    img_rks = f'<img src="{logo_rks}" alt="Program Studi Rekayasa Keamanan Siber">' if logo_rks else ""
    tampil_html(f"""
    <div class="identitas">
    {img_poli}
    {img_rks}
    <div class="teks">
    <div class="besar">Mini PBL: Build Cybersecurity for Humans</div>
    <div class="kecil">Judul proyek: Phishing Detective | Kelompok ROFADEVER</div>
    <div class="kecil">Kelas A (Reguler Malam)</div>
    <div class="kecil">Integrasi mata kuliah: Dasar Keamanan Siber, Algoritma dan Pemrograman, dan Linux Fundamental</div>
    <div class="kecil">Program Studi Rekayasa Keamanan Siber, Politeknik Negeri Batam, 2026</div>
    </div>
    </div>
    """)

# =====================================
# HALAMAN 2: DASHBOARD
# =====================================

elif st.session_state.halaman == "dashboard":

    header_halaman("Dashboard", "Pilih fitur yang ingin kamu gunakan.")

    r = st.session_state.riwayat
    total = len(r)
    n_waspada = sum(1 for x in r if x["kunci"] == "waspada")
    n_periksa = sum(1 for x in r if x["kunci"] == "periksa")
    n_aman = sum(1 for x in r if x["kunci"] == "aman")

    tampil_html(f"""
    <div class="stat-grid">
    <div class="stat"><div class="angka">{total}</div><div class="label">Pesan diperiksa</div></div>
    <div class="stat"><div class="angka" style="color:{KATEGORI_UI['waspada'][0]};">{n_waspada}</div><div class="label">{KATEGORI['waspada']['nama']}</div></div>
    <div class="stat"><div class="angka" style="color:{KATEGORI_UI['periksa'][0]};">{n_periksa}</div><div class="label">{KATEGORI['periksa']['nama']}</div></div>
    <div class="stat"><div class="angka" style="color:{KATEGORI_UI['aman'][0]};">{n_aman}</div><div class="label">{KATEGORI['aman']['nama']}</div></div>
    </div>
    """)

    kolom1, kolom2 = st.columns(2)

    with kolom1:
        kartu_menu(
            "🔍", "Deteksi pesan",
            "Baca pesan simulasi, pilih indikator, lalu lihat skornya.",
            "Mulai periksa", "deteksi", "menu_deteksi"
        )
        st.write("")
        kartu_menu(
            "📋", "Riwayat deteksi",
            "Lihat kembali semua pesan yang pernah kamu periksa.",
            "Buka riwayat", "riwayat", "menu_riwayat"
        )

    with kolom2:
        kartu_menu(
            "📚", "Panduan phishing",
            "Pelajari lima indikator phishing dan cara menghadapinya.",
            "Baca panduan", "panduan", "menu_panduan"
        )
        st.write("")
        kartu_menu(
            "ℹ️", "Tentang aplikasi",
            "Kenali tujuan aplikasi dan tim yang mengembangkannya.",
            "Lihat info", "tentang", "menu_tentang"
        )

    st.write("")
    if st.button("← Kembali ke cover", key="kembali_cover"):
        pindah("home")

# =====================================
# HALAMAN 3: DETEKSI PESAN
# =====================================

elif st.session_state.halaman == "deteksi":

    header_halaman(
        "Deteksi pesan phishing",
        "Pilih indikator phishing yang kamu temukan pada pesan simulasi."
    )

    # --- pesan simulasi ---
    id_pesan = st.radio(
        "Pilih pesan simulasi",
        options=list(PESAN_SIMULASI.keys()),
        format_func=lambda k: f"{k}: {PESAN_SIMULASI[k]['label']}",
        horizontal=True,
    )
    p = PESAN_SIMULASI[id_pesan]

    meta = f"<b>Jenis:</b> {html.escape(p['jenis'])}<br><b>Pengirim:</b> {html.escape(p['pengirim'])}"
    if p["subjek"]:
        meta += f"<br><b>Subjek:</b> {html.escape(p['subjek'])}"
    lampiran = f'<div class="lampiran">📎 {html.escape(p["lampiran"])}</div>' if p["lampiran"] else ""

    tampil_html(f"""
    <div class="pesan-box">
    <div class="simulasi-tag">Pesan simulasi, bukan data asli</div>
    <div class="pesan-meta">{meta}</div>
    <div class="pesan-isi">{html.escape(p['isi'])}</div>
    {lampiran}
    </div>
    """)

    # --- 5 indikator ---
    tampil_html('<div class="label-kecil">Indikator apa yang kamu temukan di pesan ini?</div>')
    pilihan = []
    with st.container(border=True):
        for i, ind in enumerate(INDIKATOR):
            pilihan.append(st.checkbox(ind["judul"], key=f"ind_{id_pesan}_{i}"))

    st.write("")
    if st.button("📊 Hitung skor", type="primary", width="stretch"):

        terpilih = [ind for ind, dipilih in zip(INDIKATOR, pilihan) if dipilih]
        skor, kunci = hitung_skor(len(terpilih))
        kat = KATEGORI[kunci]
        warna, ikon = KATEGORI_UI[kunci]

        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        tersimpan = tulis_log(id_pesan, skor, kat["nama"], waktu)
        st.session_state.riwayat.insert(0, {
            "waktu": waktu, "id": id_pesan, "label": p["label"],
            "skor": skor, "kunci": kunci, "nama": kat["nama"], "ikon": ikon,
            "jumlah": len(terpilih),
        })

        segmen = "".join(
            f'<div style="background:{warna}; border-color:{warna};"></div>' if i < skor else "<div></div>"
            for i in range(3)
        )

        tampil_html(f"""
        <div class="hasil" style="border-left-color:{warna};">
        <div class="ikon">{ikon}</div>
        <div>
        <div class="status" style="color:{warna};">{kat['nama']}</div>
        <div class="skor">Total skor risiko edukatif: {skor} dari 3 | {len(terpilih)} indikator dipilih</div>
        </div>
        </div>
        <div class="segmen">{segmen}</div>
        <div class="skala"><span>Rendah</span><span>Tinggi</span></div>
        """)

        st.write("")
        kiri, kanan = st.columns(2)

        with kiri:
            if terpilih:
                isi = "".join(
                    f'<div class="temuan"><div class="t-judul">{html.escape(i["judul"])}</div>'
                    f'<div class="t-desk">{html.escape(i["penjelasan"])}</div></div>'
                    for i in terpilih
                )
            else:
                isi = '<div class="temuan"><div class="t-desk">Tidak ada indikator yang dipilih.</div></div>'
            tampil_html(f'<div class="kartu"><div class="label-kecil">Indikator yang kamu pilih</div>{isi}</div>')

        with kanan:
            langkah = "".join(f"<li>{html.escape(t)}</li>" for t in kat["tindakan"])
            tampil_html(f"""
            <div class="kartu" style="border-left:4px solid {warna};">
            <div class="label-kecil">Umpan balik dan rekomendasi tindakan aman</div>
            <div class="k-desk" style="color:var(--text);">{html.escape(kat['umpan_balik'])}</div>
            <div class="saran" style="border:none; padding:0; margin:0; background:transparent;"><ul>{langkah}</ul></div>
            </div>
            """)

        catatan_log = f"Hasil simulasi disimpan ke {html.escape(FILE_LOG)}." if tersimpan else "Hasil belum bisa disimpan ke file log."
        tampil_html(f"""
        <div class="catatan">
        Hasil analisis hanya indikator edukasi dan bukan bukti pasti bahwa pesan adalah phishing.
        Skor rendah juga bukan bukti pesan aman. {catatan_log}
        </div>
        """)

    tombol_kembali()

# =====================================
# HALAMAN 4: RIWAYAT
# =====================================

elif st.session_state.halaman == "riwayat":

    header_halaman(
        "Riwayat deteksi",
        "Semua pemeriksaan pada sesi ini. Hasilnya juga dicatat di file log aplikasi."
    )

    if st.session_state.riwayat:
        st.write(f"Total pemeriksaan: **{len(st.session_state.riwayat)}**")

        for i, item in enumerate(st.session_state.riwayat, start=1):
            with st.expander(
                f"{item['ikon']}  {item['id']}: {item['label']}  |  Skor {item['skor']}/3  |  {item['nama']}"
            ):
                st.text(f"Waktu: {item['waktu']}\nIndikator dipilih: {item['jumlah']}")

        st.write("")
        if st.button("Hapus riwayat sesi ini", key="hapus_riwayat"):
            st.session_state.riwayat = []
            st.rerun()
        st.caption(f"File log: {FILE_LOG}")
    else:
        tampil_html("""
        <div class="kartu">
        <div class="k-judul">Belum ada riwayat</div>
        <div class="k-desk">Periksa pesan lewat menu Deteksi pesan, hasilnya akan muncul di sini.</div>
        </div>
        """)

    tombol_kembali()

# =====================================
# HALAMAN 5: PANDUAN
# =====================================

elif st.session_state.halaman == "panduan":

    header_halaman(
        "Panduan mengenali phishing",
        "Lima indikator yang dipakai aplikasi ini."
    )

    ikon = ["⏰", "🔗", "📎", "🔐", "🏛️"]
    kartu = "".join(
        f'<div class="kartu"><div class="chip">{ikon[i % len(ikon)]}</div>'
        f'<div class="k-judul">{html.escape(ind["judul"])}</div>'
        f'<div class="k-desk">{html.escape(ind["penjelasan"])}</div></div>'
        for i, ind in enumerate(INDIKATOR)
    )

    tampil_html(f"""
    <div class="panduan-grid">{kartu}</div>
    <div class="aman-box">
    <div class="k-judul">Kalau menerima pesan mencurigakan</div>
    <ol style="color:var(--muted); line-height:1.9; padding-left:20px; margin:8px 0 0 0; font-size:14px;">
    <li>Tahan dulu, jangan klik.</li>
    <li>Bandingkan pesan dengan lima indikator phishing.</li>
    <li>Hitung berapa indikator yang kamu temukan.</li>
    <li>Verifikasi lewat kanal resmi.</li>
    <li>Abaikan atau blokir jika berisiko.</li>
    </ol>
    </div>
    """)

    tombol_kembali()

# =====================================
# HALAMAN 6: TENTANG
# =====================================

elif st.session_state.halaman == "tentang":

    header_halaman("Tentang Phishing Detective", "Mini PBL: Build Cybersecurity for Humans.")

    tampil_html("""
    <div class="kartu">
    <div class="chip amber">🛡️</div>
    <div class="k-judul">Tujuan proyek</div>
    <div class="k-desk">
    Proyek ini bertujuan membantu pengguna mengenali indikator phishing, memahami alasan
    suatu pesan patut dicurigai, serta mengetahui langkah-langkah yang aman sebelum
    mengeklik tautan atau memberikan informasi sensitif.
    </div>
    <div class="k-desk">
    Pengguna sasaran: mahasiswa tahun pertama. Aplikasi memakai data simulasi dan tidak
    meminta password, OTP, token, kredensial, atau data pribadi sensitif.
    </div>
    </div>
    <div class="kartu" style="margin-top:14px;">
    <div class="k-judul">Kelompok ROFADEVER | Kelas A (Reguler Malam)</div>
    <div class="k-desk">
    Tegar Muhammad Rover (4332611013)<br>
    Muhammad Fadhil Hawwas (4332611018)<br>
    Ahmad Fakhur Risyad (4332611006)<br>
    Romulus Girelli (4332611028)<br>
    Desi Novianti (4332611003)
    </div>
    <div class="k-desk">
    Dosen pengajar Algoritma dan Pemrograman: Ahmad Hamim Thohari, S.S.T., M.T.<br>
    Integrasi mata kuliah: Dasar Keamanan Siber, Algoritma dan Pemrograman, dan Linux Fundamental.<br>
    Program Studi Rekayasa Keamanan Siber, Politeknik Negeri Batam, 2026.
    </div>
    </div>
    """)

    tombol_kembali()
