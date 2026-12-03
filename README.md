# Phishing Detective
6. Buka alamat yang muncul di terminal, biasanya http://localhost:8501.

## Implementasi CLI & Bukti Teknis Linux

Selain aplikasi web berbasis Streamlit, proyek ini juga dilengkapi implementasi CLI Python (`phishing_detective.py`) untuk pengujian logika deteksi indikator di lingkungan Linux sesuai rencana proposal.

- Pengujian skenario indikator dilakukan (termasuk skenario 0–3 indikator) untuk memastikan konsistensi alur penilaian.
- Artefak bukti teknis di lingkungan Linux (seperti daftar berkas, log pengujian, dan *checksum* integritas) disiapkan sebagai bagian dari dokumentasi teknis proyek.
## Struktur Proyek

```
phishing-detective/
├── app.py            # Halaman utama aplikasi
├── requirements.txt  # Daftar dependensi
├── jawaban.csv       # Hasil jawaban responden (dibuat otomatis, tidak masuk git)
├── app.py                  # Halaman utama aplikasi web (Streamlit)
├── phishing_detective.py   # Implementasi CLI Python untuk pengujian lingkungan Linux
├── requirements.txt        # Daftar dependensi
├── jawaban.csv             # Hasil jawaban responden (dibuat otomatis, tidak masuk git)
└── README.md
```

## Alur Kerja Tim (GitHub Desktop)
@@ -102,3 +110,4 @@ phishing-detective/
3. File > Clone repository > GitHub.com > pilih `desiinovii/phishing-detective`.
4. Current branch > New Branch, beri nama sesuai tugas (lihat tabel anggota).
5. Commit perubahan, lalu Push origin dan buat Pull Request ke `main`.
6. Setelah fitur utama terintegrasi ke `main`, lakukan pengujian responden/uji web sesuai rencana tim dan perbarui dokumentasi bila ada penyesuaian skema skor atau alur aplikasi.