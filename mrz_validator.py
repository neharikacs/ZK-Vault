import pytesseract
from PIL import Image
import re

# Set tesseract path manually
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


def validate_mrz(image_path):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)

    mrz_lines = [line.strip() for line in text.split("\n") if len(line.strip()) >= 30]

    if len(mrz_lines) >= 2:
        mrz = "\n".join(mrz_lines[-2:])
        pattern = r"P<\w{3}[A-Z<]{39}\n[A-Z0-9<]{43}"
        valid = bool(re.match(pattern, mrz))
        return mrz, valid
    return "MRZ not found", False
