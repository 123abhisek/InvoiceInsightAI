import pdfplumber
from pdf2image import convert_from_path
import pytesseract

def extract_text(pdf_path, scanned=False):
    if scanned:
        pages = convert_from_path(pdf_path)
        text = ""
        for page in pages:
            text += pytesseract.image_to_string(page)
    else:
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
    return text
