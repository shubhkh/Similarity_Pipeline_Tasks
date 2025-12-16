# extract_ocr.py

import pdfplumber
from pdf2image import convert_from_path
import pytesseract

def extract_text(pdf_path):
    try:
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page_number, page in enumerate(pdf.pages, start=1):
                t = page.extract_text()

                if t:
                    text += t
                else:
                    images = convert_from_path(
                        pdf_path,
                        first_page=page_number,
                        last_page=page_number
                    )
                    text += pytesseract.image_to_string(images[0])

        return text
    
    except Exception as e:
        print(f"[ERROR] extract_text: {e}")
        return ""
