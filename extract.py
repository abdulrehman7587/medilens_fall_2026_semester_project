import io
import re

import pdfplumber
import pytesseract
from PIL import Image

from ranges import NAMES

# name at the start of a line, then the first number after it is the result
PATTERNS = {
    test: re.compile(rf"^\W*(?:{alias})\b[^\d\n]*?(\d+(?:\.\d+)?)", re.I | re.M)
    for test, alias in NAMES.items()
}


def read_text(file):
    """Get text out of an uploaded txt, pdf or image."""
    data = file.getvalue()
    name = file.name.lower()

    if name.endswith(".txt"):
        return data.decode("utf-8", errors="ignore")

    if name.endswith(".pdf"):
        with pdfplumber.open(io.BytesIO(data)) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
            if text.strip():
                return text
            # scanned pdf has no text, so read every page as a picture
            return "\n".join(_ocr(p.to_image(resolution=200).original) for p in pdf.pages)

    return _ocr(Image.open(io.BytesIO(data)))


def _ocr(image):
    try:
        return pytesseract.image_to_string(image)
    except pytesseract.TesseractNotFoundError:
        return ""


def parse_values(text):
    """Find CBC results in the text. Returns {test: number}."""
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text)  # 7,500 -> 7500
    values = {}
    for test, pattern in PATTERNS.items():
        match = pattern.search(text)
        if match:
            values[test] = _to_thousands(test, float(match.group(1)))
    return values


def _to_thousands(test, value):
    # some labs write WBC and platelets as 7500 or 250000 per uL, we use thousands
    if test in ("WBC", "Platelets") and value >= 1000:
        return round(value / 1000, 1)
    return value
