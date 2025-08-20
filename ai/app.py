import streamlit as st
from streamlit_option_menu import option_menu
import runpy


st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")


selected = option_menu(
    menu_title=None,
    options=["🏠 Home", "📂 Resume Analysis", "📊 Job Match", "📈 Insights", "📥 Download Report"],
    icons=["house", "file-earmark-text", "briefcase", "bar-chart", "download"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#0f172a"},
        "icon": {"color": "white", "font-size": "20px"}, 
        "nav-link": {
            "font-size": "16px",
            "text-align": "center",
            "margin": "0px",
            "color": "white",
            "padding": "12px",
        },
        "nav-link-selected": {"background-color": "#D6BDAE" ,"color":"#5C3B2D"},
    },
)

st.markdown(
    """
    <style>
    /* Whole app background */
    .stApp {
        background-color: #FAF3E0;  /* soft cream beige */
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #FAF3E0;
    }

    /* Headings */
    h1, h2, h3, h4 {
        color: #4B2E2E;  /* deep brown */
        font-family: 'Segoe UI', sans-serif;
        font-weight: 700;
    }

    /* Paragraph / body text */
    p, div, span, label {
        color: #5C4033;  /* coffee brown */
        font-family: 'Segoe UI', sans-serif;
        font-size: 16px;
    }

    /* Buttons */
    div.stButton > button {
        background-color: #A97155;  /* terracotta */
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
        font-weight: bold;
        border: none;
    }

    div.stButton > button:hover {
        background-color: #C68B59;  /* clay hover */
        color: white;
    }

    /* Nav bar */
    .nav-link {
        color: white !important;
        font-size: 16px;
        font-weight: 500;
    }

    .nav-link-selected {
        background-color: #A97155 !important;
        color: white !important;
    }

    /* Feature cards */
    .card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        text-align: center;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
        transition: transform 0.2s, box-shadow 0.2s;
    }

    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0px 6px 18px rgba(0,0,0,0.2);
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 20px;
        color: #5C4033;
        margin-top: 40px;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)



def home_page():
    st.markdown(
        """
        <style>
        .main {background: linear-gradient(120deg, #89f7fe 0%, #66a6ff 100%);}
        .hero {text-align: center; padding: 50px 20px;}
        .hero h1 {font-size: 3rem; color: white;}
        .hero p {font-size: 1.3rem; color: #f1f1f1;}
        .card {background: #fff; border-radius: 15px; padding: 25px; text-align: center;
               box-shadow: 0px 4px 10px rgba(0,0,0,0.1);}
        .card:hover {transform: translateY(-5px); box-shadow: 0px 6px 15px rgba(0,0,0,0.2);}
        .footer {text-align: center; padding: 20px; color: #f1f1f1; margin-top: 40px;}
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
    """
    <div class="hero" style="background-color:#D6BDAE; padding:30px; border-radius:12px; text-align:center;">
        <h1 style="color:#4B2E2E; font-size:40px; font-weight:bold; margin-bottom:10px;">
            📄 AI Resume Analyzer
        </h1>
        <p style="color:#5C4033; font-size:18px; font-weight:500;">
            Your smart assistant to analyze resumes, match jobs, and gain insights 
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


    st.subheader("✨ Key Features")
    col1, col2, col3, col4 = st.columns(4)
    features = [
        ("📂 Resume Analysis", "Extract skills, contact details, and highlight strong areas."),
        ("📊 Job Match", "Compare resumes with job descriptions & get a match score."),
        ("📈 Insights", "Visualize skills gap & keyword importance with charts."),
        ("📥 Reports", "Download analysis reports in PDF/CSV for easy sharing."),
    ]
    for col, (title, desc) in zip([col1, col2, col3, col4], features):
        col.markdown(f"<div class='card'><h3>{title}</h3><p>{desc}</p></div>", unsafe_allow_html=True)

    st.subheader("💡 Why use this app?")
    st.info(
        """
        - HR-Tech projects are trending in industry.  
        - Helps students/job seekers improve their resumes.  
        - Great for recruiters to quickly filter candidates.  
        - Built with **Python + NLP + Streamlit** .
        """
    )

    st.markdown("<div class='footer'><p>  AI Resume Analyzer | Helping candidates match the right jobs  | © 2025 AI Resume Analyzer  </p></div>", unsafe_allow_html=True)



if selected == "🏠 Home":
    home_page()

elif selected == "📂 Resume Analysis":
    runpy.run_path("Resume_Analysis.py")

elif selected == "📊 Job Match":
    runpy.run_path("Job_Match.py")

elif selected == "📈 Insights":
    runpy.run_path("insights_and_visuals.py")

elif selected == "📥 Download Report":
    runpy.run_path("Report_Download.py")
