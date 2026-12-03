 🕵️ Phishing Detective

Aplikasi web edukasi untuk membantu pengguna **berhenti sejenak dan mengevaluasi pesan sebelum bertindak**.
Proyek Mini PBL mata kuliah Algoritma dan Pemrograman, Program Studi Rekayasa Keamanan Siber, Politeknik Negeri Batam (Kelas 1-A Malam, Tahun 2026).

- Kelompok: **K04 (ROFADEVER)**
- Dosen pengajar: Ahmad Hamim Thohari, S.S.T., M.T.

## Latar Belakang

Mahasiswa aktif memakai WhatsApp, Telegram, Email, dan Instagram, serta tergabung di banyak grup kelas, organisasi, dan kepanitiaan. Karena itu mereka sering menerima tautan, formulir, promo, atau pesan mendesak dari nomor yang tidak dikenal, dan sering belum terbiasa memeriksa pengirim serta alamat tautan (URL) sebelum membuka pesan.

Masalah utama yang diangkat:
1. Sulit membedakan pesan phishing dan bukan phishing.
2. Mengklik tautan dari nomor tidak dikenal (misalnya tautan bit.ly dengan kata "sebelum hangus").
3. Menerima pesan hadiah atau promo dari nomor tidak dikenal.

## Tujuan

- Melatih pengguna mengenali indikator phishing pada pesan simulasi.
- Menampilkan skor risiko edukatif, kategori, indikator yang dipilih beserta penjelasannya, dan rekomendasi tindakan yang aman.
- Mendorong kebiasaan: tahan dulu, jangan klik, periksa indikator, verifikasi lewat kanal resmi, abaikan atau blokir jika berisiko.

> **Catatan keamanan:** skor hanya alat bantu berbasis indikator sederhana. Skor rendah bukan bukti pesan aman, dan skor tinggi bukan bukti pasti phishing. Aplikasi tidak membuka URL dan tidak mengirim data pengguna ke layanan eksternal.

## Cara Kerja

Pengguna membaca pesan simulasi, lalu memilih indikator yang ditemukan:

1. Pesan mendesak pengguna untuk bertindak cepat.
2. Terdapat tautan yang tidak jelas atau mencurigakan.
3. Terdapat file yang tidak jelas atau mencurigakan.
4. Pesan meminta informasi rahasia atau sensitif.
5. Informasi pengirim menyerupai instansi resmi.

Alur algoritma: **deteksi indikator → hitung skor → kategorikan → tampilkan umpan balik**. Setiap indikator yang dipilih bernilai 1 poin (skor maksimum 3).

| Total skor | Kategori | Umpan balik |
|---|---|---|
| 0 | Tidak terdeteksi | Tidak ada indikator yang dipilih. Tetap periksa pengirim dan konteks pesan. |
| 1 | Perlu diperiksa | Ada satu indikator yang perlu diperiksa lebih lanjut. |
| 2-3 | Waspada | Beberapa indikator ditemukan. Jangan langsung mengklik tautan; verifikasi lewat kanal resmi. |

Jawaban responden disimpan ke `jawaban.csv` (dibuat otomatis, tidak masuk git).

## Anggota Kelompok

| Nama | NIM | Akun GitHub | Tugas |
|---|---|---|---|
| Tegar Muhammad Rover | 4332611013 | MuhammadRover | Penyimpanan jawaban (`fitur-simpan`) |
| Muhammad Fadhil Hawwas | 4332611018 | d1paly | Halaman pertanyaan responden (`fitur-pertanyaan`) |
| Ahmad Fakhur Risyad | 4332611006 | ahmadfakhur | Tampilan cover (`fitur-cover`) |
| Romulus Girelli | 4332611028 | romulusgireli39-rgb | README dan uji web (`fitur-docs`) |
| Desi Novianti | 4332611003 | desiinovii | Pemilik repo, daftar indikator dan pesan simulasi |

## Teknologi

- Python 3
- [Streamlit](https://streamlit.io) (tampilan web)
- pandas (pengolahan data jawaban)

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang (`python --version`).
2. Clone repository:
   ```bash
   git clone https://github.com/desiinovii/phishing-detective.git
   cd phishing-detective
   ```
3. (Opsional, disarankan) Buat virtual environment:
   ```bash
   python -m venv env
   # Windows
   env\Scripts\activate
   # macOS / Linux
   source env/bin/activate
   ```
4. Pasang dependensi:
   ```bash
   pip install -r requirements.txt
   ```
5. Jalankan aplikasi:
   ```bash
   streamlit run app.py
   ```
6. Buka alamat yang muncul di terminal, biasanya http://localhost:8501.

## Implementasi CLI & Bukti Teknis Linux

Selain aplikasi web berbasis Streamlit, proyek ini juga dilengkapi implementasi CLI Python (`phishing_detective.py`) untuk pengujian logika deteksi indikator di lingkungan Linux sesuai rencana proposal.

- Pengujian skenario indikator dilakukan (termasuk skenario 0–3 indikator) untuk memastikan konsistensi alur penilaian.
- Artefak bukti teknis di lingkungan Linux (seperti daftar berkas, log pengujian, dan *checksum* integritas) disiapkan sebagai bagian dari dokumentasi teknis proyek.
## Struktur Proyek

```
phishing-detective/
├── app.py                  # Halaman utama aplikasi web (Streamlit)
├── phishing_detective.py   # Implementasi CLI Python untuk pengujian lingkungan Linux
├── requirements.txt        # Daftar dependensi
├── jawaban.csv             # Hasil jawaban responden (dibuat otomatis, tidak masuk git)
└── README.md

```

## Alur Kerja Tim (GitHub Desktop)

1. Terima undangan kolaborator di https://github.com/notifications.
2. Pasang [GitHub Desktop](https://desktop.github.com) dan login dengan akun GitHub masing-masing.
3. File > Clone repository > GitHub.com > pilih `desiinovii/phishing-detective`.
4. Current branch > New Branch, beri nama sesuai tugas (lihat tabel anggota).
5. Commit perubahan, lalu Push origin dan buat Pull Request ke `main`.
6. Setelah fitur utama terintegrasi ke `main`, lakukan pengujian responden/uji web sesuai rencana tim dan perbarui dokumentasi bila ada penyesuaian skema skor atau alur aplikasi.