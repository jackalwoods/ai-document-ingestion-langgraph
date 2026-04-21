# tools/ocr.py

import pytesseract
from PIL import Image

def ocr_extract(file_path):
    # assuming PDF converted to image beforehand
    text = pytesseract.image_to_string(Image.open(file_path))
    return {"text": text}