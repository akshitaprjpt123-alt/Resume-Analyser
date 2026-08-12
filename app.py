import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from database import Database

from resume_parser import (
    extract_text_from_pdf,
    extract_name,
    extract_email,
    extract_phone,
    extract_linkedin,
    extract_github,
    extract_portfolio,
    extract_skills,
    predict_role,
    extract_experience
)

from scoring import (
    calculate_resume_score,
    calculate_ats_score
)

from recommender import (
    recommend_skills,
    recommend_courses,
    generate_resume_tips
)

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.main{
background:#f7f9fc;
}

.title{
font-size:42px;
font-weight:bold;
color:#1F4E79;
}

.card{

background:white;

padding:20px;

border-radius:15px;

box-shadow:0 4px 12px rgba(0,0,0,.08);

margin-bottom:15px;

}

.metric{

font-size:20px;

font-weight:bold;

}

.small{

color:gray;

}

</style>

""", unsafe_allow_html=True)

# ---------------- DATABASE ---------------- #

db = Database()

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("Navigation")

page = st.sidebar.radio(

"Go To",

[
"Resume Analyzer",
"Admin Dashboard",
"Feedback"
]

)

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Resume Analyzer":

    st.markdown("<div class='title'>AI Resume Analyzer</div>", unsafe_allow_html=True)

    st.write(
        "Upload your resume in PDF format and receive an ATS score, "
        "resume score, detected skills, role prediction, recommendations, "
        "and improvement tips."
    )

    uploaded_file = st.file_uploader(

        "Upload Resume",

        type=["pdf"]

    )

    if uploaded_file is not None:

        with st.spinner("Analyzing Resume..."):

            text = extract_text_from_pdf(uploaded_file)

            name = extract_name(text)

            email = extract_email(text)

            phone = extract_phone(text)

            linkedin = extract_linkedin(text)

            github = extract_github(text)

            portfolio = extract_portfolio(text)

            matched_skills = extract_skills(text)

            role, role_skills = predict_role(matched_skills)

            experience = extract_experience(text)

            all_skills = []

            for values in matched_skills.values():

                all_skills.extend(values)

            all_skills = sorted(list(set(all_skills)))

            resume_score = calculate_resume_score(

                text,

                all_skills,

                phone,

                email,

                linkedin,

                github

            )

            ats_score = calculate_ats_score(

                text,

                all_skills

            )

            recommended_skills = recommend_skills(

                role,

                role_skills

            )

            courses = recommend_courses(role)

            tips = generate_resume_tips(

                resume_score,

                ats_score,

                all_skills

            )
        # -----------------------------
        # SCORE CARDS
        # -----------------------------

        st.markdown("---")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                label="📄 Resume Score",
                value=f"{resume_score}/100"
            )

            st.progress(resume_score / 100)

        with c2:
            st.metric(
                label="🤖 ATS Score",
                value=f"{ats_score}/100"
            )

            st.progress(ats_score / 100)

        with c3:
            st.metric(
                label="💼 Predicted Role",
                value=role
            )

            st.write(f"Experience: **{experience}**")

        st.markdown("---")

        # -----------------------------
        # PERSONAL INFORMATION
        # -----------------------------

        st.subheader("👤 Personal Information")

        left, right = st.columns(2)

        with left:

            st.write(f"**Name:** {name}")

            st.write(f"**Email:** {email}")

            st.write(f"**Phone:** {phone}")

            st.write(f"**Experience:** {experience}")

        with right:

            st.write(f"**LinkedIn:** {linkedin}")

            st.write(f"**GitHub:** {github}")

            st.write(f"**Portfolio:** {portfolio}")

            st.write(f"**Predicted Role:** {role}")

        st.markdown("---")

        # -----------------------------
        # DETECTED SKILLS
        # -----------------------------

        st.subheader("🧠 Detected Skills")

        if len(all_skills) == 0:

            st.warning("No matching skills detected.")

        else:

            cols = st.columns(4)

            for i, skill in enumerate(all_skills):

                cols[i % 4].success(skill)

        st.markdown("---")

        # -----------------------------
        # ROLE-WISE SKILLS
        # -----------------------------

        st.subheader("📚 Skills by Category")

        if matched_skills:

            for sector, skills in matched_skills.items():

                with st.expander(f"{sector} ({len(skills)} Skills)"):

                    st.write(", ".join(skills))

        else:

            st.info("No skill categories detected.")

        st.markdown("---")

        # -----------------------------
        # RECOMMENDED SKILLS
        # -----------------------------

        st.subheader("🚀 Recommended Skills")

        if recommended_skills:

            cols = st.columns(4)

            for i, skill in enumerate(recommended_skills):

                cols[i % 4].info(skill)

        else:

            st.success("Excellent! No additional skills recommended.")

        st.markdown("---")

        # -----------------------------
        # RECOMMENDED COURSES
        # -----------------------------

        st.subheader("🎓 Recommended Courses")

        if courses:

            for course in courses:

                st.write("✅", course)

        else:

            st.info("No course recommendations available.")

        st.markdown("---")

        # -----------------------------
        # RESUME IMPROVEMENT TIPS
        # -----------------------------

        st.subheader("📝 Resume Improvement Tips")

        for tip in tips:

            st.warning(tip)

        st.markdown("---")
        # -----------------------------
        # SAVE ANALYSIS
        # -----------------------------

        st.subheader("💾 Save Analysis")

        col1, col2, col3 = st.columns(3)

        with col1:
            city = st.text_input("City")

        with col2:
            state = st.text_input("State")

        with col3:
            country = st.text_input("Country", value="India")

        if st.button("Save Resume Analysis", use_container_width=True):

            try:

                query = """
                INSERT INTO applicants
                (
                    name,
                    email,
                    phone,
                    linkedin,
                    github,
                    portfolio,
                    city,
                    state,
                    country,
                    predicted_role,
                    experience_level,
                    resume_score,
                    ats_score,
                    skills,
                    recommended_skills
                )
                VALUES
                (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """

                values = (
                    name,
                    email,
                    phone,
                    linkedin,
                    github,
                    portfolio,
                    city,
                    state,
                    country,
                    role,
                    experience,
                    resume_score,
                    ats_score,
                    ", ".join(all_skills),
                    ", ".join(recommended_skills)
                )

                db.execute(query, values)

                st.success("✅ Resume analysis saved successfully!")

            except Exception as e:

                st.error(f"Database Error : {e}")

        st.markdown("---")

        # -----------------------------
        # SKILL ANALYTICS
        # -----------------------------

        st.subheader("📊 Resume Analytics")

        left, right = st.columns(2)

        with left:

            if all_skills:

                df_skills = pd.DataFrame({
                    "Skill": all_skills,
                    "Count": [1] * len(all_skills)
                })

                fig = px.bar(
                    df_skills,
                    x="Skill",
                    y="Count",
                    title="Detected Skills"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        with right:

            score_df = pd.DataFrame({

                "Category": [

                    "Resume Score",

                    "ATS Score"

                ],

                "Score": [

                    resume_score,

                    ats_score

                ]

            })

            fig2 = px.bar(

                score_df,

                x="Category",

                y="Score",

                text="Score",

                title="Resume vs ATS"

            )

            fig2.update_traces(textposition="outside")

            st.plotly_chart(

                fig2,

                use_container_width=True

            )

        st.markdown("---")

        # -----------------------------
        # ROLE DISTRIBUTION
        # -----------------------------

        st.subheader("📈 Skill Category Distribution")

        if matched_skills:

            labels = []

            values = []

            for sector, skills in matched_skills.items():

                labels.append(sector)

                values.append(len(skills))

            pie_df = pd.DataFrame({

                "Sector": labels,

                "Skills": values

            })

            pie = px.pie(

                pie_df,

                names="Sector",

                values="Skills",

                hole=.45,

                title="Skills by Domain"

            )

            st.plotly_chart(

                pie,

                use_container_width=True

            )

        st.markdown("---")

        # -----------------------------
        # DOWNLOAD REPORT
        # -----------------------------

        st.subheader("📥 Download Report")

        report = pd.DataFrame({

            "Field": [

                "Name",

                "Email",

                "Phone",

                "LinkedIn",

                "GitHub",

                "Portfolio",

                "Role",

                "Experience",

                "Resume Score",

                "ATS Score",

                "Skills",

                "Recommended Skills"

            ],

            "Value": [

                name,

                email,

                phone,

                linkedin,

                github,

                portfolio,

                role,

                experience,

                resume_score,

                ats_score,

                ", ".join(all_skills),

                ", ".join(recommended_skills)

            ]

        })

        csv = report.to_csv(index=False).encode("utf-8")

        st.download_button(

            label="⬇ Download Analysis Report",

            data=csv,

            file_name=f"{name}_resume_analysis.csv",

            mime="text/csv",

            use_container_width=True

        )

        st.markdown("---")
st.markdown(
    """
    <h4>AI Resume Analyzer</h4>
    <p>Built using Python, Streamlit, MySQL, spaCy, PyMuPDF and Plotly.</p>
    """,
    unsafe_allow_html=True
)