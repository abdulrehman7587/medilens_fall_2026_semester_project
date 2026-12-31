import re

# lines that start with these words usually hold personal details
LABELS = re.compile(
    r"^\s*(patient|name|father|husband|mr|mrs|ms|mrn|lab no|lab id|ref(?:erred)? by|"
    r"doctor|dr|address|contact|phone|mobile|cnic|age|sex|gender)\b.*$",
    re.I | re.M,
)

# personal numbers that can hide inside other lines
OTHERS = [
    r"\b\d{5}-\d{7}-\d\b",             # CNIC with dashes
    r"\b\d{13}\b",                      # CNIC without dashes
    r"(?:\+92|0)3\d{2}[- ]?\d{7}\b",   # mobile number
    r"[\w.+-]+@[\w-]+\.[\w.]+",         # email
]


def scrub(text):
    """Hide personal details. Returns the clean text and how many things were hidden."""
    text, hidden = LABELS.subn("[hidden]", text)
    for pattern in OTHERS:
        text, n = re.subn(pattern, "[hidden]", text)
        hidden += n
    return text, hidden
