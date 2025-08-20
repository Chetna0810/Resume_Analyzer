import streamlit as st

st.markdown("<h2 style='color:#4CAF50;'>📊 Job Match</h2>", unsafe_allow_html=True)

if "resume_text" not in st.session_state or "job_desc" not in st.session_state:
    st.warning("⚠️ Please upload a resume & job description in **Resume Analysis** first.")
else:
    st.write("📄 **Resume Uploaded Successfully**")
    st.write("📝 **Job Description Provided**")
    st.success(f"✅ Match Score: {st.session_state['match_score']*100:.2f}%")
