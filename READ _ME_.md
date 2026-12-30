# MediLens AI

MediLens AI is a Python-based healthcare application that explains blood reports in simple language, using the Groq AI API.

## Features
- **Report analysis:** upload a report as PDF, PNG, JPG or text, and see which values are normal, high or low.
- **Value editing (What-If):** change test values and see how the results change.
- **AI Doctor:** ask about your report in English, Urdu or Roman Urdu.
- **Health Trends:** compare reports over time on a graph.

## Built with
Python, Streamlit, Groq, pdfplumber, Tesseract OCR (pytesseract), Pillow and pandas.

## How to run (Windows)
1. Download `medilens_portable (1).zip` from this repository and extract it.
2. Open the `medilens` folder and double-click `START.bat`.
3. When asked, paste your Groq API key into the file that opens, save and close it.

Manual setup (install Tesseract OCR first to read image reports):

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```

Put your Groq key in `.env` before running. Never upload `.env` to GitHub.

## Disclaimer
MediLens AI gives educational information only. It cannot diagnose or treat. Always talk to a qualified doctor about your results.
