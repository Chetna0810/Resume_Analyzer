import streamlit as st
import pdfplumber
import spacy
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


nlp = spacy.load("en_core_web_sm")

st.markdown("<h2 style='color:#4CAF50;'>📂 Resume Analysis</h2>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("📂 Upload your Resume (PDF/TXT)", type=["pdf", "txt"])
job_desc = st.text_area("📝 Paste the Job Description here")

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_contact_info(text):
    email = re.findall(r"[\w\.-]+@[\w\.-]+", text)
    phone = re.findall(r"\+?\d[\d -]{8,12}\d", text)
    return email, phone

if uploaded_file and job_desc:
    if uploaded_file.name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_file)
    else:
        resume_text = uploaded_file.read().decode("utf-8")

  
    st.session_state["resume_text"] = resume_text
    st.session_state["job_desc"] = job_desc

    email, phone = extract_contact_info(resume_text)
    st.session_state["email"] = email[0] if email else "Not found"
    st.session_state["phone"] = phone[0] if phone else "Not found"

   
    vectorizer = CountVectorizer().fit([resume_text, job_desc])
    vectors = vectorizer.transform([resume_text, job_desc])
    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]
    st.session_state["match_score"] = similarity

  
    st.write(f"**Email:** {st.session_state['email']}")
    st.write(f"**Phone:** {st.session_state['phone']}")
    st.progress(int(similarity * 100))
    st.success(f" Match Score: {similarity*100:.2f}%")
