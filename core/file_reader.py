import io
import pdfplumber
import docx
def read_txt(file):
    return file.read().decode("utf-8", errors="ignore")

def read_pdf(file):
    if pdfplumber is None:
        return "[pdfplumber not installed]"
    text_parts = []
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text_parts.append(page.extract_text() or "")
    return "\n".join(text_parts)

def read_docx(file):
    if docx is None:
        return "[python-docx not installed]"
    document = docx.Document(file)
    return "\n".join(p.text for p in document.paragraphs)

def read_any(uploaded):
    if not uploaded: return ""
    name = uploaded.name.lower()
    data = uploaded.read()
    bio = io.BytesIO(data)
    if name.endswith(".pdf"): return read_pdf(bio)
    elif name.endswith(".docx"): return read_docx(bio)
    return read_txt(io.BytesIO(data))
