"""Generate PDF laporan praktikum FlaskRouting (fpdf2)."""
import pathlib

from fpdf import FPDF

ROOT = pathlib.Path(__file__).resolve().parent
SHOTS = ROOT / "my_app" / "docs" / "screenshots"
APP_PY = ROOT / "my_app" / "app.py"
LOGIN_HTML = ROOT / "my_app" / "templates" / "login.html"

NAMA = "Muhammad Arya Habil Damara"
NIM = "20230140202"
KELAS = "B"
MATKUL = "Pemrograman Platform"
PERTEMUAN = "Pertemuan 13"
JUDUL = "HTTP Methods, HTML Templates & API Testing in Flask Routing"
REPO = "https://github.com/axen4u/FlaskRouting_202.git"

TEAL = (15, 118, 110)
DARK = (31, 41, 55)
GRAY = (107, 114, 128)
CODEBG = (245, 247, 250)
CODEBORDER = (214, 220, 230)
REDBG = (254, 242, 242)
REDBORDER = (254, 202, 202)
REDFG = (185, 28, 28)

PDF_PATH = ROOT / f"FlaskRouting_Muhammad Arya Habil Damara_202.pdf"


class PDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*GRAY)
        self.cell(0, 6, f"FlaskRouting  -  {NAMA} ({NIM})",
                  align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*CODEBORDER)
        self.set_line_width(0.2)
        self.y += 1
        self.line(self.l_margin, self.y, self.w - self.r_margin, self.y)
        self.y += 4

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*GRAY)
        self.cell(0, 6, f"Halaman {self.page_no()}", align="C")


def heading(pdf, text, size=13):
    pdf.set_font("Helvetica", "B", size)
    pdf.set_text_color(*TEAL)
    pdf.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(*DARK)
    pdf.y += 2


def code_block(pdf, code, size=7.3):
    """Kotak kode dengan line-height dalam mm, otomatis lanjut ke halaman baru."""
    pdf.set_font("Courier", "", size)
    pdf.set_text_color(*DARK)
    line_h = size * 0.353 * 1.32          # ~1.32x tinggi font, dalam mm
    x0 = pdf.l_margin
    w = pdf.w - pdf.l_margin - pdf.r_margin
    char_w = pdf.get_string_width("M")
    max_chars = max(20, int((w - 4) / char_w))

    wrapped = []
    for ln in code.expandtabs(4).splitlines():
        if ln == "":
            wrapped.append("")
            continue
        while len(ln) > max_chars:
            wrapped.append(ln[:max_chars])
            ln = ln[max_chars:]
        wrapped.append(ln)

    pdf.set_auto_page_break(False)
    while wrapped:
        capacity = int((pdf.h - pdf.b_margin - pdf.y - 4) / line_h) - 1
        if capacity < 4:
            pdf.add_page()
            continue
        chunk = wrapped[:capacity]
        wrapped = wrapped[capacity:]
        h = len(chunk) * line_h + 3.5
        y0 = pdf.y
        pdf.set_fill_color(*CODEBG)
        pdf.set_draw_color(*CODEBORDER)
        pdf.set_line_width(0.2)
        pdf.rect(x0, y0, w, h, style="DF")
        pdf.set_xy(x0 + 2, y0 + 1.8)
        for ln in chunk:
            pdf.cell(w - 4, line_h, ln, new_x="LMARGIN", new_y="NEXT")
        pdf.y = y0 + h + 4
        if wrapped:
            pdf.add_page()
    pdf.set_auto_page_break(True, margin=14)


def info_row(pdf, label, value):
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*GRAY)
    pdf.cell(35, 7, label, new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(pdf.l_margin)
    # value di kanan label
    pdf.set_xy(pdf.l_margin + 35, pdf.get_y() - 7)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 7, value, new_x="LMARGIN", new_y="NEXT")


def screenshot(pdf, filename, caption):
    from PIL import Image, ImageChops
    path = SHOTS / filename
    max_w = pdf.w - pdf.l_margin - pdf.r_margin
    max_h = 160

    # buang area putih berlebih di bawah konten (full-page screenshot punya sisa kosong)
    im = Image.open(path).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bbox = ImageChops.difference(im, bg).getbbox()
    if bbox:
        pad = 12
        im = im.crop((
            max(bbox[0] - pad, 0),
            max(bbox[1] - pad, 0),
            min(bbox[2] + pad, im.size[0]),
            min(bbox[3] + pad, im.size[1]),
        ))

    iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w = iw * ratio
    h = ih * ratio
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*TEAL)
    pdf.cell(0, 6, caption, new_x="LMARGIN", new_y="NEXT")
    pdf.y += 2
    x = pdf.l_margin + (max_w - w) / 2
    y = pdf.get_y()
    img_tmp = SHOTS / ("trim_" + filename)
    im.save(img_tmp)
    pdf.image(str(img_tmp), w=w, h=h, x=x, y=y)
    pdf.set_draw_color(*CODEBORDER)
    pdf.set_line_width(0.25)
    pdf.rect(x, y, w, h, style="D")
    pdf.y = y + h + 3


def build():
    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=14)
    pdf.set_margins(15, 15, 15)
    pdf.add_page()

    # ===== COVER =====
    pdf.set_fill_color(*TEAL)
    pdf.rect(0, 0, pdf.w, 42, style="F")
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(15, 12)
    pdf.cell(0, 9, "LAPORAN PRAKTIKUM", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    pdf.set_xy(15, 23)
    pdf.cell(0, 6, f"{MATKUL} - {PERTEMUAN}", new_x="LMARGIN", new_y="NEXT")
    pdf.set_xy(15, 30)
    pdf.cell(0, 6, JUDUL, new_x="LMARGIN", new_y="NEXT")

    pdf.y = 52
    pdf.set_text_color(*DARK)
    heading(pdf, "1. Identitas", 14)
    info_row(pdf, "Nama", NAMA)
    info_row(pdf, "NIM", NIM)
    info_row(pdf, "Kelas", KELAS)
    info_row(pdf, "Mata Kuliah", MATKUL)
    info_row(pdf, "Pertemuan", PERTEMUAN)
    info_row(pdf, "Topik", "HTTP Methods, HTML Templates & API Testing in Flask Routing")
    pdf.y += 2

    heading(pdf, "2. Deskripsi Tugas", 14)
    pdf.set_font("Helvetica", "", 10)
    desc = ("Pada materi Web Form dengan Flask URL, file HTML masih digunakan "
            "sebagai halaman form login secara mentah. Tugas: perbaiki kode pada "
            "@app.route() sehingga file HTML digunakan melalui Flask (render_template), "
            "dengan mempelajari materi 'Menambahkan file HTML ke Python'.")
    pdf.multi_cell(0, 5.5, desc, new_x="LMARGIN", new_y="NEXT")
    pdf.y += 2

    heading(pdf, "3. Analisis & Perbaikan", 14)
    pdf.set_font("Helvetica", "", 10)
    analisis = (
        "SEBELUM: route mengembalikan HTML/string mentah, sehingga Flask tidak "
        "memproses Jinja2, base.html tidak terpakai, dan tidak ada mekanisme "
        "mengirim pesan error ke halaman.\n"
        "SESUDAH: setiap @app.route() mengembalikan render_template('<file>.html'). "
        "Flask mengambil file dari folder templates/, memproses tag Jinja2 "
        "({% extends %}, {% block %}, {{ }}, {% if %}, {% for %}), mengirim data "
        "dari Python ke template, lalu mengirim HTML hasil render ke browser."
    )
    pdf.multi_cell(0, 5.5, analisis, new_x="LMARGIN", new_y="NEXT")
    pdf.y += 2

    # sebelum vs sesudah
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*REDFG)
    pdf.cell(0, 6, "Sebelum (salah):", new_x="LMARGIN", new_y="NEXT")
    code_block(pdf,
               "@app.route(\"/login\")\n"
               "def login():\n"
               "    return open(\"login.html\").read()   # string mentah, tanpa Jinja2\n")
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*TEAL)
    pdf.cell(0, 6, "Sesudah (benar):", new_x="LMARGIN", new_y="NEXT")
    code_block(pdf,
               "@app.route(\"/login\", methods=[\"GET\", \"POST\"])\n"
               "def login():\n"
               "    if request.method == \"POST\":\n"
               "        name = request.form.get(\"username\", \"\").strip()\n"
               "        password = request.form.get(\"password\", \"\")\n"
               "        if not name or not password:\n"
               "            return render_template(\"login.html\",\n"
               "                error=\"Username dan password wajib diisi.\",\n"
               "                username=name), 400\n"
               "        session[\"username\"] = name\n"
               "        return redirect(url_for(\"welcome\", name=name))\n"
               "    return render_template(\"login.html\")\n")

    # ===== KODE LENGKAP =====
    pdf.add_page()
    heading(pdf, "4. Kode Lengkap app.py (Sudah Diperbaiki)", 14)
    code_block(pdf, APP_PY.read_text(encoding="utf-8"))

    pdf.add_page()
    heading(pdf, "5. Kode Template login.html", 14)
    code_block(pdf, LOGIN_HTML.read_text(encoding="utf-8"), size=7.0)

    # ===== HASIL EKSEKUSI =====
    pdf.add_page()
    heading(pdf, "6. Hasil Eksekusi Project (Screenshot Full)", 14)

    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*DARK)
    hasil = (
        "Aplikasi dijalankan dengan 'python app.py' pada http://127.0.0.1:5000. "
        "Setiap halaman dirender Flask dari folder templates/ dan diuji dengan curl.\n"
        "GET  /                        -> 200\n"
        "GET  /login                   -> 200\n"
        "GET  /books                   -> 200\n"
        "POST /login (field kosong)    -> 400 (login.html dirender ulang + pesan error)\n"
        "POST /login (valid)           -> 302 redirect ke /welcome?name=Arya\n"
        "GET  /welcome?name=Arya       -> 200 \"Hello, Arya!\""
    )
    pdf.multi_cell(0, 5.5, hasil, new_x="LMARGIN", new_y="NEXT")
    pdf.y += 3

    screenshot(pdf, "01_home.png", "Gambar 1. Halaman utama / (GET /)")
    pdf.add_page()
    screenshot(pdf, "02_login_form.png", "Gambar 2. Form login dari templates/login.html (GET /login)")
    pdf.add_page()
    screenshot(pdf, "03_login_error.png",
               "Gambar 3. Validasi gagal - halaman dirender ulang dengan pesan error (POST, 400)")
    pdf.add_page()
    screenshot(pdf, "04_welcome_setelah_login.png",
               "Gambar 4. Login berhasil - redirect ke /welcome?name=Arya (Hello, Arya!)")
    pdf.add_page()
    screenshot(pdf, "05_books.png", "Gambar 5. Daftar buku hasil loop Jinja2 {% for %} (GET /books)")

    # ===== REPOSITORY =====
    pdf.add_page()
    heading(pdf, "7. Repository GitHub", 14)
    pdf.set_font("Courier", "B", 11)
    pdf.set_text_color(*TEAL)
    pdf.multi_cell(0, 7, REPO, new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(*DARK)
    pdf.set_font("Helvetica", "", 10)
    pdf.y += 2
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(0, 5.5,
                   "Project lengkap (kode, template, screenshot, requirements, README) "
                   "sudah di-push ke repository di atas pada branch main.",
                   new_x="LMARGIN", new_y="NEXT")

    pdf.output(str(PDF_PATH))
    print("OK:", PDF_PATH, PDF_PATH.stat().st_size, "bytes")


if __name__ == "__main__":
    build()
