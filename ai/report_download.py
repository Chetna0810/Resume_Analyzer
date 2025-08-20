import streamlit as st
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import io

st.markdown("<h2 style='color:#4CAF50;'>📥 Download Report</h2>", unsafe_allow_html=True)

if "resume_text" not in st.session_state:
    st.warning("⚠️ Please upload a resume first in **Resume Analysis**.")
else:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("AI Resume Analyzer Report", styles["Title"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"📧 Email: {st.session_state.get('email','')}", styles["Normal"]))
    story.append(Paragraph(f"📞 Phone: {st.session_state.get('phone','')}", styles["Normal"]))
    story.append(Paragraph(f"✅ Match Score: {st.session_state.get('match_score',0)*100:.2f}%", styles["Normal"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Job Description:", styles["Heading2"]))
    story.append(Paragraph(st.session_state["job_desc"], styles["Normal"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Extracted Resume Text:", styles["Heading2"]))
    story.append(Paragraph(st.session_state["resume_text"][:1000] + "...", styles["Normal"]))  # shorten

    doc.build(story)

    st.download_button(
        label="📥 Download PDF Report",
        data=buffer.getvalue(),
        file_name="resume_analysis_report.pdf",
        mime="application/pdf",
    )
