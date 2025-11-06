import streamlit as st
from io import BytesIO
import os, re, shutil, datetime, pandas as pd, zipfile
from pathlib import Path
import docx2txt
import fitz
from PIL import Image
import pytesseract
import dateparser
import PyPDF2

# ----- Configuración -----
DEFAULT_BLUE = "#003399"
LOGO_PATH = "logo_ford_fiorasi.png"
APP_TITLE = "Ford Fiorasi – Procesador de Antecedentes Disciplinarios"
OUTPUT_FOLDER = "procesados_output"
LANG_OCR = "spa"
# --------------------------

st.set_page_config(page_title=APP_TITLE, layout="wide", page_icon=":briefcase:")

if "color" not in st.session_state:
    st.session_state.color = DEFAULT_BLUE
if "use_ocr" not in st.session_state:
    st.session_state.use_ocr = True

# ---------- Encabezado ----------
col1, col2 = st.columns([1,6])
with col1:
    st.image(LOGO_PATH, width=180)
with col2:
    st.markdown(f"<h1 style='color:{st.session_state.color};margin-left:20px'>{APP_TITLE}</h1>", unsafe_allow_html=True)

# ---------- Configuración ----------
with st.expander("⚙️ Ajustes / Configuración"):
    st.session_state.color = st.color_picker("Color institucional", st.session_state.color)
    st.session_state.use_ocr = st.checkbox("Activar OCR español para PDF escaneados", True)

st.markdown("---")
st.write("Subí tus archivos (.docx o .pdf) y presioná **Procesar antecedentes**.")

uploaded_files = st.file_uploader("Archivos a procesar", accept_multiple_files=True, type=["pdf", "docx"])

# ---------- Funciones auxiliares ----------
def extract_text_docx(bts):
    tmp = "tmp.docx"
    with open(tmp, "wb") as f:
        f.write(bts)
    text = docx2txt.process(tmp)
    os.remove(tmp)
    return text or ""

def extract_text_pdf(bts):
    text = ""
    try:
        reader = PyPDF2.PdfReader(BytesIO(bts))
        for p in reader.pages:
            txt = p.extract_text() or ""
            text += txt + "\n"
    except:
        pass
    if text.strip():
        return text
    if st.session_state.use_ocr:
        try:
            doc = fitz.open(stream=bts, filetype="pdf")
            alltext = []
            for page in doc:
                pix = page.get_pixmap(matrix=fitz.Matrix(2,2))
                img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                t = pytesseract.image_to_string(img, lang=LANG_OCR)
                allte
