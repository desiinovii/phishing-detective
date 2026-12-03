#!/usr/bin/env bash
# Uji endpoint /simpan. Jalankan server dulu di terminal lain: python3 app.py
URL="http://127.0.0.1:5000/simpan"
H="Content-Type: application/json"

echo "1) Valid (harus 200 tersimpan)"
curl -s -w " [HTTP %{http_code}]\n" -X POST "$URL" -H "$H" \
  -d '{"jawaban":{"q1":4,"q2":5,"q3":3},"saran":"sudah jelas"}'

echo "2) Nilai di luar 1-5 (harus 400)"
curl -s -w " [HTTP %{http_code}]\n" -X POST "$URL" -H "$H" \
  -d '{"jawaban":{"q1":9,"q2":5,"q3":3}}'

echo "3) Pertanyaan kurang (harus 400)"
curl -s -w " [HTTP %{http_code}]\n" -X POST "$URL" -H "$H" \
  -d '{"jawaban":{"q1":4}}'

echo "4) Bukan angka (harus 400)"
curl -s -w " [HTTP %{http_code}]\n" -X POST "$URL" -H "$H" \
  -d '{"jawaban":{"q1":"empat","q2":5,"q3":3}}'

echo "5) Bukan JSON (harus 400)"
curl -s -w " [HTTP %{http_code}]\n" -X POST "$URL" -H "$H" -d 'halo'

echo
echo "Isi file jawaban dan izinnya:"
cat ~/phishing_detective/jawaban.jsonl
ls -ld ~/phishing_detective
ls -l ~/phishing_detective/jawaban.jsonl
