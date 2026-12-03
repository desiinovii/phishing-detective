from flask import Flask

from simpan import bp_simpan

app = Flask(__name__)
app.register_blueprint(bp_simpan)


@app.get("/")
def beranda():
    return "Phishing Detective - halaman awal (akan diganti fitur-cover)"


# Fitur lain mendaftarkan route lewat modul sendiri, misalnya:
# from pertanyaan import bp_pertanyaan
# app.register_blueprint(bp_pertanyaan)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
