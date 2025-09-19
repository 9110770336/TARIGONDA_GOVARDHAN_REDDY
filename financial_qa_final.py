# financial_qa_final.py (concise)
import streamlit as st
import pdfplumber, pandas as pd, io, os, re, requests, json
from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
load_dotenv()
OLLAMA_HOST = os.getenv('OLLAMA_HOST'); OLLAMA_MODEL = os.getenv('OLLAMA_MODEL')
def read_pdf_bytes(b): 
    import pdfplumber; texts=[]
    with pdfplumber.open(io.BytesIO(b)) as pdf:
        for p in pdf.pages: texts.append(p.extract_text() or "")
    return "\n\n".join([t for t in texts if t])
def read_excel_bytes(b):
    return pd.read_excel(io.BytesIO(b), sheet_name=None, engine='openpyxl')
st.title('Financial Document Q&A Assistant')
uploaded = st.file_uploader('Upload PDF or Excel', type=['pdf','xlsx'])
if uploaded:
    if uploaded.name.lower().endswith('.pdf'):
        text = read_pdf_bytes(uploaded.read())
    else:
        sheets = read_excel_bytes(uploaded.read()); text = '\n\n'.join([s.head(10).to_csv(index=False) for s in sheets.values()])
    st.subheader('Preview'); st.text(text[:1000])
    q = st.text_input('Ask a question about this document')
    if q:
        # simple keyword fallback
        lines = text.split('\n')
        ans = None
        for line in lines:
            if any(w in line.lower() for w in ['revenue','profit','expense']):
                ans = line; break
        if ans: st.write('Answer (fallback):', ans)
        else: st.write('No direct match found.')
else:
    st.info('Upload a file to start.')
