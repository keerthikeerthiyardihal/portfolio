KEERTHI YARDIHAL - Resume and Bio-data website

Open index.html to view the site. No installation needed.

PAGES:  index.html (Home) | resume.html | biodata.html
DOWNLOAD: the button on every page downloads ONE PDF containing both
          (page 1 = resume, page 2 = bio-data). Separate PDFs are also in /downloads.

ADD YOUR PERSONAL DETAILS (email, phone, date of birth, father's name, address...):
  1. Open build_pdf.py and fill in the DETAILS block at the top.
  2. Run:  pip install reportlab pypdf pillow
           python build_pdf.py      (rebuilds the PDFs)
           python make_pages.py     (rebuilds the web pages)
  Any field left "" is left out.

HOST IT FREE (cloud platform, needed for the assignment):
  Netlify:  go to app.netlify.com/drop and drag this whole folder onto the page.
  GitHub Pages: upload the folder to a repository, then Settings > Pages > Deploy from branch.
