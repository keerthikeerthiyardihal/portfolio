"""Generates index.html, resume.html, biodata.html using the same details as build_pdf.py."""
import html
from build_pdf import *

DL = "downloads/Keerthi_Yardihal_Resume_and_BioData.pdf"
e = html.escape

def page(fname, title, active, body):
    def a(href, label, key):
        return f'<a href="{href}"' + (' class="on" aria-current="page"' if key == active else "") + f">{label}</a>"
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | {NAME}</title>
<meta name="description" content="Resume and bio-data of {NAME}, Computer Science and Engineering student at MITK, Kundapura.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=Figtree:wght@400;500;700&display=swap">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<header><div class="wrap bar">
<a class="brand" href="index.html">{NAME}</a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav">{a("index.html","Home","home")}{a("resume.html","Resume","resume")}{a("biodata.html","Bio-data","bio")}
<a class="dl" href="{DL}" download>Download Resume + Bio-data</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap"><span>&copy; 2026 {NAME}. B.E. Computer Science and Engineering, MITK Kundapura.</span>
<a href="{DL}" download>Download Resume + Bio-data (PDF)</a></div></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.7.1/jquery.min.js"></script>
<script src="js/main.js"></script>
</body></html>'''
    open(fname, "w", encoding="utf-8").write(out)

sign = f'<div class="sign"><img src="assets/signature.png" alt="Signature of {NAME}"><span>{NAME}</span></div>'
tags = lambda items: "".join(f'<span class="tag">{e(i)}</span>' for i in items)
lis = lambda items: "<ul class='dots'>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

# ---------- projects (horizontal boxes)
proj = ""
for i, (t, stack, pts) in enumerate(PROJECTS, 1):
    proj += f'<article class="project p{i}"><h3>{e(t)}</h3><p class="stack">{e(stack)}</p>{lis(pts)}</article>'
projects = f'''<section><div class="wrap"><h2>Projects</h2>
<p class="sub">Move your cursor over a box to see it change colour.</p>
<div class="projects">{proj}</div></div></section>'''

# ---------- home
contact = "".join(f"<p><b>{k}:</b> {e(v)}</p>" for k, v in DETAILS.items() if k in ("Email", "Phone") and v)
home = f'''<section class="hero"><div class="wrap"><div>
<h1>{NAME}</h1>
<p class="role">Computer Science and Engineering student, MITK Kundapura</p>
<p class="lead">{e(OBJECTIVE)}</p>
<div class="actions"><a class="btn primary" href="{DL}" download>Download Resume + Bio-data</a>
<a class="btn ghost" href="resume.html">View resume</a><a class="btn ghost" href="biodata.html">View bio-data</a></div>
<p class="note">One click downloads a single PDF with the resume (page 1) and the bio-data (page 2).</p>
{contact}{sign}</div>
<div class="portrait"><img src="assets/photo.jpg" alt="Portrait of {NAME}"></div></div></section>
{projects}'''
page("index.html", "Home", "home", home)

# ---------- resume
grades = "".join(f'<div class="g{" cg" if "CGPA" in l else ""}"><small>{l}</small><b>{v}</b></div>' for l, v in ACADEMICS)
skills = "".join(f"<p><b>{k}:</b> {e(v)}</p>" for k, v in SKILLS)
edu = "".join(f"<p><b>{e(d)}</b></p><p>{e(i)}, {y}</p>" for d, i, y in EDU)
resume = f'''<section class="hero" style="padding-bottom:24px"><div class="wrap"><div>
<h1>Resume</h1><p class="role">{NAME}</p><p class="lead">{e(OBJECTIVE)}</p>
<div class="actions"><a class="btn primary" href="{DL}" download>Download Resume + Bio-data</a></div>{sign}</div>
<div class="portrait"><img src="assets/photo.jpg" alt="Portrait of {NAME}"></div></div></section>
<section class="alt"><div class="wrap grid2">
<div class="panel"><h3>Education</h3>{edu}</div>
<div class="panel"><h3>Skills</h3>{skills}</div></div></section>
<section><div class="wrap"><h2>Academic performance</h2><p class="sub">Semester grade point averages (SGPA) and yearly CGPA.</p><div class="grades">{grades}</div></div></section>
{projects}
<section class="alt"><div class="wrap grid2">
<div class="panel"><h3>Certifications and courses</h3>{lis(CERTS)}</div>
<div class="panel"><h3>Languages</h3><p>{tags(LANGS)}</p><h3 style="margin-top:18px">Interests</h3><p>{tags(HOBBIES)}</p></div></div></section>'''
page("resume.html", "Resume", "resume", resume)

# ---------- bio-data
rows = [("Full name", NAME)]
for k in ("Father's Name", "Date of Birth", "Gender", "Nationality"):
    if DETAILS.get(k): rows.append((k, DETAILS[k]))
rows.append(("Languages known", ", ".join(LANGS)))
for k in ("Email", "Phone", "Address"):
    if DETAILS.get(k): rows.append((k, DETAILS[k]))
kv = lambda r: '<table class="kv">' + "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in r) + "</table>"
edu_rows = [("Degree", "Bachelor of Engineering, Computer Science and Engineering"),
            ("Institution", "Moodlakatte Institute of Technology (MITK), Kundapura"),
            ("Year of graduation", "2028"),
            ("Academic record", "Sem 1: 6.45 | Sem 2: 6.76 | Sem 3: 6.76 | Sem 4: 6.53"),
            ("Year-wise CGPA", "Year 1: 7.00 | Year 2: 6.65")]
skill_rows = [("Technical skills", "C, Python, Java, SQL, HTML, CSS, JavaScript"),
              ("Certifications", "Data Analytics, Python Concurrency, AI Fundamentals, UX Design"),
              ("Hobbies", ", ".join(HOBBIES))]
bio = f'''<section><div class="wrap"><h1 style="font-size:2.8rem">Bio-data</h1>
<p class="sub">Personal and academic details of {NAME}.</p>
<div class="bio"><div class="portrait"><img src="assets/photo.jpg" alt="Passport photo of {NAME}"></div>
<div><h2 style="font-size:1.4rem">Personal details</h2>{kv(rows)}
<h2 style="font-size:1.4rem">Educational details</h2>{kv(edu_rows)}
<h2 style="font-size:1.4rem">Skills and interests</h2>{kv(skill_rows)}
<div class="decl"><p>I hereby declare that the information furnished above is true and correct to the best of my knowledge and belief.</p>{sign}</div>
<p style="margin-top:28px"><a class="btn primary" href="{DL}" download>Download Resume + Bio-data</a></p></div></div></div></section>'''
page("biodata.html", "Bio-data", "bio", bio)
print("pages written")
