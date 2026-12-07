# FlaskRouting_202

Tugas Praktikum Pemrograman Platform — Pertemuan 13
**HTTP Methods, HTML Templates & Routing**

| | |
|---|---|
| Nama | Muhammad Arya Habil Damara |
| NIM | 20230140202 |
| Kelas | B |
| Mata Kuliah | Pemrograman Platform |

## Masalah

Awalnya file `login.html` hanya dikirim sebagai teks HTML mentah dari route,
sehingga Flask **tidak memproses template** Jinja2 (`{% extends %}`, `{{ ... }}`),
`base.html` tidak terpakai, dan route tidak bisa mengirim pesan error ke halaman.

## Perbaikan

Semua handler `@app.route()` sekarang mengembalikan `render_template()`:

```python
from flask import Flask, render_template, request, redirect, url_for, session

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not name or not password:
            return render_template("login.html",
                                   error="Username dan password wajib diisi.",
                                   username=name), 400

        session["username"] = name
        return redirect(url_for("welcome", name=name))

    return render_template("login.html")
```

Alur `render_template()`:

1. Flask mencari file di folder `templates/` (konvensi wajib).
2. Jinja2 memproses `{% extends %}`, `{% block %}`, `{{ variabel }}`, `{% if %}`, `{% for %}`.
3. Data dari Python (`error`, `username`, `books`) masuk ke template.
4. Hasil akhir berupa HTML murni dikirim ke browser.

## Struktur Project

```
pertemuan13/
├── app.py                     # seluruh route Flask (sudah diperbaiki)
├── templates/
│   ├── base.html              # layout induk (nav, css, js)
│   ├── index.html             # halaman utama / welcome
│   ├── books.html             # daftar buku (loop Jinja2)
│   └── login.html             # form login + slot pesan error
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   └── img/logo.png
├── docs/screenshots/          # bukti eksekusi
├── tools_screenshot.py        # skrip pengambil screenshot (Playwright)
├── requirements.txt
└── README.md
```

## Route

| Route | Method | Template | Keterangan |
|---|---|---|---|
| `/` | GET | `index.html` | Halaman utama |
| `/login` | GET, POST | `login.html` | GET tampilkan form, POST proses login |
| `/welcome` | GET | `index.html` | Menampilkan `Hello, <nama>!` |
| `/books` | GET | `books.html` | List buku via `{% for %}` |
| `/logout` | GET | — | Hapus session, redirect ke `/` |

## Cara Menjalankan

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python app.py
```

Buka <http://127.0.0.1:5000>.

## Bukti Eksekusi (curl)

```text
GET  /                        -> 200
GET  /login                   -> 200
GET  /books                   -> 200
POST /login (field kosong)    -> 400  (login.html dirender ulang + pesan error)
POST /login (valid)           -> 302  redirect ke /welcome?name=Arya
GET  /welcome?name=Arya       -> 200  "Hello, Arya!"
```

## Screenshot

| File | Isi |
|---|---|
| `docs/screenshots/01_home.png` | Halaman utama |
| `docs/screenshots/02_login_form.png` | Form login dari `templates/login.html` |
| `docs/screenshots/03_login_error.png` | Validasi gagal, halaman dirender ulang dengan pesan error |
| `docs/screenshots/04_welcome_setelah_login.png` | Redirect sukses ke `/welcome?name=Arya` |
| `docs/screenshots/05_books.png` | Daftar buku hasil loop Jinja2 |
