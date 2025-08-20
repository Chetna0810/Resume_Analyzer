import streamlit as st
import spacy
import pdfplumber

st.title("AI Resume Analyzer")

resume_file = st.file_uploader("Upload your Resume (PDF or TXT)", type=["pdf", "txt"])
job_desc = st.text_area("Paste the Job Description here")

nlp = spacy.load("en_core_web_sm")

def extract_keywords(text):
    doc = nlp(text)
    keywords = [chunk.text.strip() for chunk in doc.noun_chunks if len(chunk.text.strip()) > 1]
    return set(keywords)

resume_text = ""
if resume_file is not None:
    if resume_file.type == "application/pdf":
        with pdfplumber.open(resume_file) as pdf:
            for page in pdf.pages:
                resume_text += page.extract_text() or ""
    else:
        resume_text = resume_file.read().decode("utf-8")

resume_keywords = extract_keywords(resume_text) if resume_text else set()
jd_keywords = extract_keywords(job_desc) if job_desc else set()

if resume_keywords and jd_keywords:
    matching = resume_keywords & jd_keywords
    match_score = round(len(matching) / max(len(jd_keywords), 1) * 100, 2)

    st.subheader("Match Results")
    st.write(f"**Match Score:** {match_score}%")
    st.write("**Matching Skills:**", list(matching))
    st.write("**Missing (JD) Skills:**", list(jd_keywords - resume_keywords))
