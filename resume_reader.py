import pdfplumber
def read_resume(path):
    resume=""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            resume+=page.extract_text()
    return resume
