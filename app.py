

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import base64

from extractor import extract_text, extract_sections
from parser import (
    extract_entities,
    extract_education,
    count_experience_years
)
from scorer import calculate_ats_score
from llm_insights import generate_feedback

st.set_page_config(
    page_title="ATS Resume Analyzer",
    layout="wide"
)


def display_pdf(file):
    base64_pdf = base64.b64encode(file.read()).decode("utf-8")

    pdf_display = f"""
    <iframe
        src="data:application/pdf;base64,{base64_pdf}"
        width="100%"
        height="600"
        type="application/pdf">
    </iframe>
    """

    st.markdown(pdf_display, unsafe_allow_html=True)


def build_prompt(
    total_score,
    score_data,
    resume_full_text,
    jd_text
):
    return f"""
You are an expert technical recruiter.

ATS Score:
{total_score}

Matched Skills:
{', '.join(score_data['matched_skills'])}

Missing Skills:
{', '.join(score_data['missing_skills'])}

Resume:
{resume_full_text}

Job Description:
{jd_text}

Provide:

1. Strengths
2. Weaknesses
3. Missing Skills Impact
4. ATS Optimization Tips
5. Final Recommendation

Be specific and actionable.
"""


def run_app():

    st.title("🤖 AI ATS Resume Analyzer")

    st.markdown(
        """
Upload a resume and job description to:

- Calculate ATS score
- Identify missing skills
- Analyze formatting
- Get AI recruiter feedback
"""
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Resume")
        resume_file = st.file_uploader(
            "Upload Resume PDF",
            type=["pdf"]
        )

    with col2:
        st.subheader("Job Description")

        jd_file = st.file_uploader(
            "Upload JD PDF",
            type=["pdf"]
        )

        jd_text_input = st.text_area(
            "Or paste Job Description",
            height=250
        )

    resume_text = ""
    jd_text = ""

    if resume_file:

        resume_text = extract_text(resume_file)

        st.success("Resume uploaded successfully")

        with st.expander("View Resume"):
            resume_file.seek(0)
            display_pdf(resume_file)

    if jd_file:

        jd_text = extract_text(jd_file)

        st.success("Job Description uploaded successfully")

        with st.expander("View JD"):
            jd_file.seek(0)
            display_pdf(jd_file)

    elif jd_text_input:

        jd_text = jd_text_input

    if st.button("Analyze Resume"):

        if not resume_text:
            st.error("Please upload a resume")
            return

        sections = extract_sections(resume_text)

        resume_full_text = sections["full"]

        edu_level = extract_education(
            sections.get("education", "")
        )

        years_exp = count_experience_years(
            sections.get("experience", "")
        )

        score_data = calculate_ats_score(
            resume_full_text,
            jd_text,
            edu_level,
            years_exp
        )

        total_score = score_data["total"]

        st.subheader("ATS Score")

        st.metric(
            label="Overall ATS Score",
            value=f"{total_score}/100"
        )

        st.progress(total_score / 100)

        st.subheader("Score Breakdown")

        for key, value in score_data["breakdown"].items():
            st.write(f"**{key}:** {value}")

        st.subheader("Skills Analysis")

        st.write(
            "**Matched Skills:**",
            ", ".join(score_data["matched_skills"])
            if score_data["matched_skills"]
            else "None"
        )

        st.write(
            "**Missing Skills:**",
            ", ".join(score_data["missing_skills"])
            if score_data["missing_skills"]
            else "None"
        )

        st.subheader("Formatting Checks")

        for check, status in score_data["format_checks"].items():

            st.write(
                f"{'✅' if status else '❌'} {check}"
            )

        st.subheader("AI Recruiter Feedback")

        with st.spinner("Generating AI feedback..."):

            prompt = build_prompt(
                total_score,
                score_data,
                resume_full_text,
                jd_text
            )

            feedback = generate_feedback(prompt)

            st.markdown(feedback)


if __name__ == "__main__":
    run_app()
