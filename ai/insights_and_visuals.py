import streamlit as st
import matplotlib.pyplot as plt
import spacy

# Load NLP model
nlp = spacy.load("en_core_web_sm")

st.markdown("<h2 style='color:#4CAF50;'>📊 Insights & Visuals</h2>", unsafe_allow_html=True)

# Check if resume text is available
if "resume_text" not in st.session_state:
    st.warning("⚠️ Please upload a resume first in the **Resume Analysis** page.")
else:
    resume_text = st.session_state["resume_text"]

    # Predefined skill list
    skill_keywords = [
        "Python", "Java", "C++", "SQL", "Machine Learning", "Deep Learning",
        "NLP", "Statistics", "Excel", "Communication", "Teamwork", "Leadership"
    ]

    # Extract skills
    skill_scores = {}
    for skill in skill_keywords:
        if skill.lower() in resume_text.lower():
            skill_scores[skill] = 80 + (len(skill) % 20)  # Dummy scoring logic
        else:
            skill_scores[skill] = 40

    # Bar Chart
    labels = list(skill_scores.keys())
    values = list(skill_scores.values())

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.bar(labels, values, color="skyblue")
    ax.set_ylabel("Proficiency Score")
    ax.set_title("Resume Skill Proficiency")
    plt.xticks(rotation=45)

    st.pyplot(fig)

    # Insights
    top_skills = sorted(skill_scores.items(), key=lambda x: x[1], reverse=True)[:3]
    weak_skills = sorted(skill_scores.items(), key=lambda x: x[1])[:3]

    st.subheader("🔎 Insights")
    st.success(f"⭐ Strong Skills: {', '.join([s[0] for s in top_skills])}")
    st.warning(f"⚠️ Needs Improvement: {', '.join([s[0] for s in weak_skills])}")
