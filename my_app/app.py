"""
FlaskRouting - HTTP Methods, HTML Templates & Routing
Nama  : Muhammad Arya Habil Damara
NIM   : 20230140202
Kelas : B

PERBAIKAN UTAMA
Sebelumnya halaman form login dikirim sebagai string HTML / file mentah,
sehingga Flask tidak memproses Jinja2, tidak bisa memakai base.html,
dan tidak bisa mengirim pesan error ke halaman.

Sekarang setiap @app.route() mengembalikan render_template("<file>.html", ...)
yang membuat Flask mengambil file dari folder templates/, memproses tag
Jinja2, lalu mengirim HTML hasil render ke browser.
"""

from flask import (
    Flask,            # kelas aplikasi Flask
    redirect,         # untuk redirect setelah login berhasil
    render_template,  # dipakai untuk mengirim file HTML dari folder templates/
    request,          # membaca data HTTP (args, form, json)
    session,          # menyimpan status login
    url_for,          # membangun URL berdasarkan nama fungsi route
)

app = Flask(__name__)
app.secret_key = "20230140202-flask-routing"

# Data contoh: daftar buku
BOOKS = ["Clean Code", "Fluent Python", "Flask Web Development"]


@app.route("/")
def index():
    # render_template -> Flask mencari templates/index.html
    return render_template("index.html")


@app.route("/books")
def books_page():
    # Data dari Python dikirim ke template, lalu diulang dengan {% for %}
    return render_template(
        "books.html",
        user=session.get("username", "Guest"),
        books=BOOKS,
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    """
    GET  : tampilkan form login dari templates/login.html
    POST : baca data form, validasi, lalu redirect ke halaman welcome
    """
    if request.method == "POST":
        # .get() dipakai agar tidak crash kalau field tidak dikirim
        name = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not name or not password:
            # Handler yang sama me-render ulang form beserta pesan error
            return render_template(
                "login.html",
                error="Username dan password wajib diisi.",
                username=name,
            ), 400

        # Simpan nama user di session supaya bisa dipakai halaman lain
        session["username"] = name
        return redirect(url_for("welcome", name=name))

    # request.method == "GET" -> tampilkan form kosong
    return render_template("login.html")


@app.route("/welcome")
def welcome():
    # Nama diambil dari query string ?name=..., jika kosong pakai session
    name = request.args.get("name") or session.get("username", "")
    return render_template("index.html", user=name)


@app.route("/logout")
def logout():
    # Hapus session lalu kembali ke halaman utama
    session.pop("username", None)
    return redirect(url_for("index"))


if __name__ == "__main__":
    # debug=True -> auto reload setiap app.py disimpan
    app.run(debug=True)
