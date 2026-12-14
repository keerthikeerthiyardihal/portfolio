"""
Builds the three downloadable PDFs for the website:
  downloads/Keerthi_Yardihal_Resume.pdf
  downloads/Keerthi_Yardihal_BioData.pdf
  downloads/Keerthi_Yardihal_Resume_and_BioData.pdf   (both together)

Fill in the DETAILS below, then run:   python build_pdf.py
Any detail left as "" is simply left out of the PDFs.
"""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import simpleSplit, ImageReader
from pypdf import PdfWriter, PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "downloads")
os.makedirs(OUT, exist_ok=True)

NAME = "Keerthi Yardihal"

# ---- Fill these in (leave "" to hide) -------------------------------------
DETAILS = {
    "Email": "",
    "Phone": "",
    "Date of Birth": "",
    "Father's Name": "",
    "Gender": "",
    "Nationality": "",
    "Address": "",
    "Place": "",          # used in the bio-data declaration
}
# ---------------------------------------------------------------------------

OBJECTIVE = ("Third-year Computer Science and Engineering student with hands-on project "
             "experience in Python and web development. Seeking an opportunity to apply my "
             "programming and problem-solving skills, learn new technologies, and contribute "
             "positively to the growth of the organization.")

EDU = [("Bachelor of Engineering, Computer Science and Engineering",
        "Moodlakatte Institute of Technology (MITK), Kundapura", "2024 - 2028")]

ACADEMICS = [("Sem 1", "6.45"), ("Sem 2", "6.76"), ("Year 1 CGPA", "7.00"),
             ("Sem 3", "6.76"), ("Sem 4", "6.53"), ("Year 2 CGPA", "6.65")]

SKILLS = [("Programming", "C, Python, Java"),
          ("Web", "HTML, CSS, JavaScript"),
          ("Database", "SQL"),
          ("Strengths", "Debugging, logical analysis, problem solving")]

PROJECTS = [
    ("Distributed Blood Bank Management System", "Python, JavaScript, HTML, CSS",
     ["Developed a web-based platform to connect blood donors with recipients.",
      "Built a system for managing blood bank information and facilitating blood requests.",
      "Explored distributed application development and web deployment."]),
    ("PALASH-AI: AI-Powered Vernacular Learning Platform", "AI, Web",
     ["Developed a prototype supporting multilingual education in tribal communities.",
      "Designed a learning platform focused on vernacular pedagogy and language accessibility."]),
]

CERTS = ["Fundamentals of Data Analytics", "Data Analytics for Managers",
         "Python Concurrent Programming", "Multiprocessing and Multithreading in Python",
         "Artificial Intelligence for All", "Elements of an AI Architecture",
         "Google Data Analytics", "Foundation of UX Design",
         "English Communication for Tech Professionals"]

LANGS = ["English", "Kannada"]
HOBBIES = ["Henna art", "Cooking", "Dancing", "Singing", "Sports"]

INK = HexColor("#23265A")
AMBER = HexColor("#F2A541")
TEXT = HexColor("#26283A")
MUTED = HexColor("#6B6E85")
LINE = HexColor("#DAD9E6")
SOFT = HexColor("#F3F2F9")

SIG = os.path.join(HERE, "assets", "signature.png")
PHOTO_SQ = os.path.join(HERE, "assets", "photo_square.jpg")
PHOTO = os.path.join(HERE, "assets", "photo.jpg")
W, H = A4


def para(c, text, x, y, width, font="Helvetica", size=9.5, lead=13.5, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    for line in simpleSplit(text, font, size, width):
        c.drawString(x, y, line)
        y -= lead
    return y


def bullets(c, items, x, y, width, size=9.5, lead=13.2, color=TEXT):
    for it in items:
        c.setFillColor(AMBER)
        c.circle(x + 2.5, y + 3, 1.7, stroke=0, fill=1)
        y = para(c, it, x + 11, y, width - 11, size=size, lead=lead, color=color)
        y -= 2
    return y


def signature_block(c, x, y, label_align="left"):
    """Signature image with a rule and the printed name under it."""
    sw = 120
    sh = sw * 248 / 388
    c.drawImage(SIG, x, y, width=sw, height=sh, mask="auto")
    c.setStrokeColor(MUTED)
    c.setLineWidth(0.6)
    c.line(x, y - 2, x + 150, y - 2)
    c.setFont("Helvetica-Bold", 9.5)
    c.setFillColor(TEXT)
    c.drawString(x, y - 15, NAME)
    c.setFont("Helvetica", 8)
    c.setFillColor(MUTED)
    c.drawString(x, y - 26, "Signature")


# ------------------------------------------------------------------ RESUME
def build_resume(path):
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle(f"{NAME} - Resume")
    c.setAuthor(NAME)
    SB = 196  # sidebar width

    c.setFillColor(INK)
    c.rect(0, 0, SB, H, stroke=0, fill=1)
    c.setFillColor(AMBER)
    c.rect(SB, 0, 4, H, stroke=0, fill=1)

    # Photo (circle)
    d = 116
    cx, cy = SB / 2, H - 40 - d / 2
    c.saveState()
    p = c.beginPath()
    p.circle(cx, cy, d / 2)
    c.clipPath(p, stroke=0, fill=0)
    c.drawImage(PHOTO_SQ, cx - d / 2, cy - d / 2, width=d, height=d)
    c.restoreState()
    c.setStrokeColor(AMBER)
    c.setLineWidth(2.5)
    c.circle(cx, cy, d / 2 + 2, stroke=1, fill=0)

    x, tw = 22, SB - 44
    y = cy - d / 2 - 34

    def side_head(t, y):
        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(AMBER)
        c.drawString(x, y, t)
        c.setStrokeColor(AMBER)
        c.setLineWidth(0.8)
        c.line(x, y - 4, x + tw, y - 4)
        return y - 20

    contact = [(k, v) for k, v in DETAILS.items() if k in ("Email", "Phone", "Address") and v]
    if contact:
        y = side_head("Contact", y)
        for k, v in contact:
            y = para(c, v, x, y, tw, size=9, lead=12, color=white) - 5
        y -= 6

    y = side_head("Skills", y)
    for k, v in SKILLS:
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(white)
        c.drawString(x, y, k)
        y -= 12
        y = para(c, v, x, y, tw, size=9, lead=12, color=HexColor("#D5D6EC")) - 6
    y -= 6

    y = side_head("Languages", y)
    for l in LANGS:
        y = para(c, l, x, y, tw, size=9.5, color=white, lead=13)
    y -= 12

    y = side_head("Interests", y)
    for h in HOBBIES:
        y = para(c, h, x, y, tw, size=9.5, color=white, lead=13)

    # ---- Main column
    mx = SB + 4 + 26
    mw = W - mx - 30
    y = H - 62
    c.setFont("Helvetica-Bold", 28)
    c.setFillColor(INK)
    c.drawString(mx, y, NAME)
    y -= 20
    c.setFont("Helvetica", 11)
    c.setFillColor(MUTED)
    c.drawString(mx, y, "B.E. Computer Science and Engineering  |  MITK, Kundapura")
    y -= 30

    def head(t, y):
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(INK)
        c.drawString(mx, y, t)
        c.setStrokeColor(LINE)
        c.setLineWidth(0.8)
        c.line(mx, y - 5, mx + mw, y - 5)
        c.setFillColor(AMBER)
        c.rect(mx, y - 6.2, 34, 2.4, stroke=0, fill=1)
        return y - 22

    y = head("Career Objective", y)
    y = para(c, OBJECTIVE, mx, y, mw) - 12

    y = head("Education", y)
    for deg, inst, yrs in EDU:
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(TEXT)
        c.drawString(mx, y, deg)
        y -= 13
        c.setFont("Helvetica", 9.5)
        c.setFillColor(MUTED)
        c.drawString(mx, y, inst)
        c.drawRightString(mx + mw, y, yrs)
        y -= 13.5
    y -= 12

    y = head("Academic Performance", y)
    colw = mw / 3
    for i, (lab, val) in enumerate(ACADEMICS):
        col, row = i % 3, i // 3
        bx = mx + col * colw
        by = y - row * 42
        is_cgpa = "CGPA" in lab
        c.setFillColor(INK if is_cgpa else SOFT)
        c.roundRect(bx, by - 30, colw - 8, 34, 5, stroke=0, fill=1)
        c.setFont("Helvetica", 8)
        c.setFillColor(HexColor("#D5D6EC") if is_cgpa else MUTED)
        c.drawString(bx + 8, by - 9, lab)
        c.setFont("Helvetica-Bold", 13)
        c.setFillColor(AMBER if is_cgpa else INK)
        c.drawString(bx + 8, by - 24, val)
    y -= 2 * 42 + 14

    y = head("Projects", y)
    for title, stack, pts in PROJECTS:
        c.setFont("Helvetica-Bold", 10.2)
        c.setFillColor(TEXT)
        c.drawString(mx, y, title)
        y -= 12.5
        c.setFont("Helvetica-Oblique", 8.8)
        c.setFillColor(MUTED)
        c.drawString(mx, y, stack)
        y -= 14
        y = bullets(c, pts, mx, y, mw, size=9.3) - 5
    y -= 4

    y = head("Certifications and Courses", y)
    y = bullets(c, CERTS, mx, y, mw, size=9.2, lead=12.4)

    signature_block(c, mx + mw - 150, 64)
    c.showPage()
    c.save()


# ---------------------------------------------------------------- BIO-DATA
def build_biodata(path):
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle(f"{NAME} - Bio-data")
    c.setAuthor(NAME)

    c.setFillColor(INK)
    c.rect(0, H - 120, W, 120, stroke=0, fill=1)
    c.setFillColor(AMBER)
    c.rect(0, H - 124, W, 4, stroke=0, fill=1)
    c.setFont("Helvetica-Bold", 30)
    c.setFillColor(white)
    c.drawString(48, H - 62, "BIO-DATA")
    c.setFont("Helvetica", 12)
    c.setFillColor(HexColor("#D5D6EC"))
    c.drawString(48, H - 86, NAME)

    # passport photo on the right, overlapping the band
    pw, ph = 104, 132
    px, py = W - 48 - pw, H - 70 - ph + 24
    c.setFillColor(white)
    c.rect(px - 4, py - 4, pw + 8, ph + 8, stroke=0, fill=1)
    c.drawImage(PHOTO, px, py, width=pw, height=ph, preserveAspectRatio=True, anchor="n")
    c.setStrokeColor(AMBER)
    c.setLineWidth(1.5)
    c.rect(px - 4, py - 4, pw + 8, ph + 8, stroke=1, fill=0)

    x, w = 48, W - 96
    y = H - 168

    def head(t, y):
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(INK)
        c.drawString(x, y, t)
        c.setStrokeColor(LINE)
        c.setLineWidth(0.8)
        c.line(x, y - 5, x + w, y - 5)
        c.setFillColor(AMBER)
        c.rect(x, y - 6.2, 34, 2.4, stroke=0, fill=1)
        return y - 24

    def rows(pairs, y):
        for i, (k, v) in enumerate(pairs):
            lines = simpleSplit(v, "Helvetica", 10, w - 150)
            h = 15 * len(lines) + 8
            if i % 2 == 0:
                c.setFillColor(SOFT)
                c.rect(x - 6, y - h + 11, w + 12, h, stroke=0, fill=1)
            c.setFont("Helvetica-Bold", 10)
            c.setFillColor(INK)
            c.drawString(x, y, k)
            c.setFont("Helvetica", 10)
            c.setFillColor(TEXT)
            for ln in lines:
                c.drawString(x + 150, y, ln)
                y -= 15
            y -= 8
        return y

    personal = [("Full Name", NAME)]
    for k in ("Father's Name", "Date of Birth", "Gender", "Nationality"):
        if DETAILS.get(k):
            personal.append((k, DETAILS[k]))
    personal.append(("Languages Known", ", ".join(LANGS)))
    for k in ("Email", "Phone", "Address"):
        if DETAILS.get(k):
            personal.append((k, DETAILS[k]))

    # the photo sits at the right; keep the first table below it
    y = min(y, py - 34)
    y = head("Personal Details", y)
    y = rows(personal, y)
    y -= 10

    y = head("Educational Details", y)
    y = rows([("Degree", "Bachelor of Engineering, Computer Science and Engineering"),
              ("Institution", "Moodlakatte Institute of Technology (MITK), Kundapura"),
              ("Year of Graduation", "2028"),
              ("Academic Record", "Sem 1: 6.45 | Sem 2: 6.76 | Sem 3: 6.76 | Sem 4: 6.53"),
              ("Year-wise CGPA", "Year 1: 7.00 | Year 2: 6.65")], y)
    y -= 10

    y = head("Skills and Interests", y)
    y = rows([("Technical Skills", "C, Python, Java, SQL, HTML, CSS, JavaScript"),
              ("Certifications", "Data Analytics, Python Concurrency, AI Fundamentals, UX Design"),
              ("Hobbies", ", ".join(HOBBIES))], y)
    y -= 14

    y = head("Declaration", y)
    y = para(c, "I hereby declare that the information furnished above is true and correct "
                "to the best of my knowledge and belief.", x, y, w, size=10, lead=15)

    sy = 92
    c.setFont("Helvetica", 10)
    c.setFillColor(TEXT)
    place = DETAILS.get("Place")
    c.drawString(x, sy + 30, "Place: " + (place if place else "_______________"))
    c.drawString(x, sy + 10, "Date:  _______________")
    signature_block(c, x + w - 150, sy)
    c.showPage()
    c.save()


if __name__ == "__main__":
    r = os.path.join(OUT, "Keerthi_Yardihal_Resume.pdf")
    b = os.path.join(OUT, "Keerthi_Yardihal_BioData.pdf")
    both = os.path.join(OUT, "Keerthi_Yardihal_Resume_and_BioData.pdf")
    build_resume(r)
    build_biodata(b)
    wr = PdfWriter()
    for f in (r, b):
        for pg in PdfReader(f).pages:
            wr.add_page(pg)
    wr.add_metadata({"/Title": f"{NAME} - Resume and Bio-data", "/Author": NAME})
    with open(both, "wb") as fh:
        wr.write(fh)
    print("Built:", r, b, both, sep="\n  ")
