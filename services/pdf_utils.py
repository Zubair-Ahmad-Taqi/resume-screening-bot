import PyPDF2
from io import BytesIO

def extract_text_from_pdf(file_bytes) -> str:
    """
    Extracts text from a PDF file uploaded via Streamlit.
    """
    pdf_reader = PyPDF2.PdfReader(BytesIO(file_bytes))
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text.strip()
