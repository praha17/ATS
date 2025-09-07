# import streamlit as st
# import os
# import io
# import base64
# from PIL import Image
# import pdf2image
# import google.generativeai as genai
# from dotenv import load_dotenv

# load_dotenv()
# genai.configure(api_key=os.getenv("GOOGLE_SPI_KEY"))

# def get_gemini_response(system_prompt, pdf_content, job_description):
#     model = genai.GenerativeModel("gemini-1.5-flash")
#     response = model.generate_content([
#         {"role": "user", "parts": [{"text": job_description}]},   # job description
#         {"role": "user", "parts": [pdf_content[0]]},              # resume (image)
#         {"role": "user", "parts": [{"text": system_prompt}]}      # instructions (HR evaluation)
#     ])
#     return response.text

# def input_pdf_setup(uploaded_file):
#     if uploaded_file is None:
#         raise FileNotFoundError("No file uploaded")
#     images = pdf2image.convert_from_bytes(uploaded_file.read())
#     first_page = images[0]
#     img_byte_arr = io.BytesIO()
#     first_page.save(img_byte_arr, format='JPEG')
#     img_byte_arr = img_byte_arr.getvalue()
#     pdf_parts = [{
#         "inline_data": {
#             "mime_type": "image/jpeg",
#             "data": base64.b64encode(img_byte_arr).decode()
#         }
#     }]
#     return pdf_parts

# # -------------------------
# # Streamlit App
# # -------------------------
# st.set_page_config(page_title="ATS Resume Expert")
# st.header("ATS Tracking System")

# input_text = st.text_area("Job Description: ", key="input")
# uploaded_file = st.file_uploader("Upload your resume (PDF)...", type=["pdf"])

# if uploaded_file is not None:
#     st.success("✅ PDF Uploaded Successfully")

# # -------------------------
# # Prompts
# # -------------------------
# input_prompt1 = """
# You are an experienced HR with tech experience in the field of Data Science, 
# Full Stack Web Development, Big Data Engineering, DevOps, and Data Analysis. 
# Your task is to review the provided resume against the job description 
# for the profiles. Please share your professional evaluation on whether the candidate's 
# profile aligns with the job, and highlight the strengths and weaknesses of the applicant 
# in relation to the specified job.
# """

# input_prompt3 = """
# You are a skilled APS (Applicant Profile Specialist) with deep understanding 
# of technical roles in Data Science, Full Stack Web Development, Big Data Engineering, 
# DevOps, and Data Analytics. 
# Your task is to review the uploaded resume against the job description. 
# Provide a professional evaluation of the candidate, highlighting strengths, technical expertise, 
# and areas for improvement. Clearly indicate whether the candidate’s profile aligns with 
# the job requirements and provide actionable suggestions to enhance their suitability. 
# Also give me the percentage match for the job description. First, the output should come as percentage and then keywords missing.
# """

# skill_gap_prompt = """
# You are an ATS system. Extract all technical and soft skills from the job description 
# and the uploaded resume. Compare them. 
# Return:
# 1. ✅ Skills present in both.
# 2. ❌ Skills missing from the resume.
# 3. Extra skills in the resume not mentioned in the JD.
# Output in a neat bullet point format.
# """

# job_fit_prompt = """
# You are a career coach. Based on the resume and job description,
# suggest other job titles that would be a better fit for the candidate.
# Explain briefly why each alternative role fits.
# """

# resume_improve_prompt = """
# You are a professional resume writer. Review the candidate's resume 
# against the job description. Suggest improvements:
# - Stronger action verbs
# - Quantifiable achievements
# - More relevant keywords
# Return suggestions as bullet points with example rewrites.
# """

# interview_prompt = """
# You are an HR recruiter. Based on the job description and resume,
# generate 5-7 likely interview questions:
# - 3 technical questions
# - 2 behavioral questions
# - 2 role-specific scenario questions
# """

# # -------------------------
# # Buttons & Actions
# # -------------------------
# if st.button("Tell Me about the resume") and uploaded_file:
#     pdf_content = input_pdf_setup(uploaded_file)
#     response = get_gemini_response(input_prompt1, pdf_content, input_text)
#     st.subheader("Resume Review")
#     st.write(response)

# if st.button("Percentage Match") and uploaded_file:
#     pdf_content = input_pdf_setup(uploaded_file)
#     response = get_gemini_response(input_prompt3, pdf_content, input_text)
#     st.subheader("Percentage Match")
#     st.write(response)

# if st.button("Analyze Skill Gap") and uploaded_file:
#     pdf_content = input_pdf_setup(uploaded_file)
#     response = get_gemini_response(skill_gap_prompt, pdf_content, input_text)
#     st.subheader("Skill Gap Analysis")
#     st.write(response)

# if st.button("Improve My Resume") and uploaded_file:
#     pdf_content = input_pdf_setup(uploaded_file)
#     response = get_gemini_response(resume_improve_prompt, pdf_content, input_text)
#     st.subheader("Resume Improvement Suggestions")
#     st.write(response)

# if st.button("Suggest Job Fits") and uploaded_file:
#     pdf_content = input_pdf_setup(uploaded_file)
#     response = get_gemini_response(job_fit_prompt, pdf_content, input_text)
#     st.subheader("Job Fit Suggestions")
#     st.write(response)

# if st.button("Generate Interview Questions") and uploaded_file:
#     pdf_content = input_pdf_setup(uploaded_file)
#     response = get_gemini_response(interview_prompt, pdf_content, input_text)
#     st.subheader("Interview Questions")
#     st.write(response)
# app.py - polished Streamlit layout for ATS Resume Expert
import streamlit as st
import os
import io
import base64
from PIL import Image
import pdf2image
import google.generativeai as genai
from dotenv import load_dotenv
import time

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_SPI_KEY"))

# ------------------------
# Utility functions (keep your implementation)
# ------------------------
def get_gemini_response(system_prompt, pdf_content, job_description, model_name="gemini-1.5-flash"):
    """
    Calls the Gemini model. Uses a gentle default model 'gemini-1.5-flash' to reduce quota usage.
    Returns the response text or raises an exception from the SDK.
    """
    model = genai.GenerativeModel(model_name)
    response = model.generate_content([
        {"role": "user", "parts": [{"text": job_description}]},   # job description
        {"role": "user", "parts": [pdf_content[0]]},              # resume (image inline_data)
        {"role": "user", "parts": [{"text": system_prompt}]}      # instructions
    ])
    return response.text

def input_pdf_setup(uploaded_file):
    if uploaded_file is None:
        raise FileNotFoundError("No file uploaded")
    images = pdf2image.convert_from_bytes(uploaded_file.read())
    first_page = images[0]
    img_byte_arr = io.BytesIO()
    first_page.save(img_byte_arr, format='JPEG')
    img_byte_arr = img_byte_arr.getvalue()
    pdf_parts = [{
        "inline_data": {
            "mime_type": "image/jpeg",
            "data": base64.b64encode(img_byte_arr).decode()
        }
    }]
    return pdf_parts

# ------------------------
# Prompts
# ------------------------
input_prompt1 = """
You are an experienced HR manager with technical expertise in Data Science, 
Full Stack Web Development, Big Data Engineering, DevOps, and Data Analysis.
Please review the uploaded resume against the job description. Highlight strengths, weaknesses,
technical fit, and overall suitability in a professional tone.
"""

input_prompt3 = """
You are an Applicant Profile Specialist (APS). Evaluate the uploaded resume against the job description.
1) Give a Percentage Match (0-100).
2) List missing keywords/skills.
3) Provide a short summary justification for the score.
"""

skill_gap_prompt = """
You are an ATS system. Extract technical and soft skills from the job description and the resume,
compare them, and return:
- Skills present in both
- Skills missing from the resume
- Extra skills present in the resume not in the JD
Format as clear bullets.
"""

resume_improve_prompt = """
You are a professional resume writer. For the uploaded resume and the job description:
- Suggest improved bullet points (use metrics where possible)
- Suggest better keywords and action verbs
Return examples with before -> after style.
"""

job_fit_prompt = """
You are a career coach. Based on the resume and job description, suggest 3 alternative job titles
that fit the candidate better, and explain briefly why each suits the candidate.
"""

interview_prompt = """
You are an HR recruiter. Based on the job description and resume, generate:
- 3 technical interview questions
- 2 behavioral questions
- 2 scenario-based role-specific questions
Provide short ideal answer pointers as well.
"""

# ------------------------
# Streamlit UI: Sidebar (controls)
# ------------------------
st.set_page_config(page_title="ATS Resume Expert", layout="wide")
st.markdown("<h1 style='text-align:center'>ATS Resume Expert</h1>", unsafe_allow_html=True)
st.write("A mini career copilot — upload a resume and paste a job description to analyze.")

with st.sidebar:
    st.header("Inputs")
    input_text = st.text_area("Job Description", height=220, key="input")
    uploaded_file = st.file_uploader("Upload resume (PDF)", type=["pdf"])
    st.markdown("---")
    st.caption("Model (switch if quota issues):")
    model_choice = st.selectbox("Choose model", ["gemini-1.5-flash", "gemini-1.5-pro"], index=0)
    st.markdown("---")
    st.caption("Quick actions")
    run_review = st.button("1) Review Resume")
    run_percentage = st.button("2) Percentage Match")
    run_skill_gap = st.button("3) Skill Gap")
    run_improve = st.button("4) Improve Resume")
    run_fit = st.button("5) Suggest Job Fits")
    run_questions = st.button("6) Interview Questions")

# ------------------------
# Main area: tabs for outputs
# ------------------------
tabs = st.tabs(["Overview", "Skill Gap", "Improve Resume", "Interview Qs", "Job Fit", "Logs"])
overview_tab, skill_tab, improve_tab, interview_tab, jobfit_tab, logs_tab = tabs

# function to run request and handle quota/network errors nicely
def run_query(prompt):
    if uploaded_file is None or not input_text.strip():
        st.error("Please upload a resume PDF and paste a job description first.")
        return None
    try:
        pdf_content = input_pdf_setup(uploaded_file)
    except Exception as e:
        st.error(f"Error preparing PDF: {e}")
        return None

    with st.spinner("Contacting Gemini..."):
        try:
            res = get_gemini_response(prompt, pdf_content, input_text, model_name=model_choice)
            return res
        except Exception as e:
            # Show a helpful message and include the original exception text
            st.error("API error: " + str(e))
            return None

if run_review:
    res = run_query(input_prompt1)
    if res: 
        with overview_tab:
            st.subheader("Resume Review")
            st.write(res)

if run_percentage:
    res = run_query(input_prompt3)
    if res:
        with overview_tab:
            st.subheader("Percentage Match")
            st.write(res)

if run_skill_gap:
    res = run_query(skill_gap_prompt)
    if res:
        with skill_tab:
            st.subheader("Skill Gap Analysis")
            st.write(res)

if run_improve:
    res = run_query(resume_improve_prompt)
    if res:
        with improve_tab:
            st.subheader("Resume Improvement Suggestions")
            st.write(res)

if run_fit:
    res = run_query(job_fit_prompt)
    if res:
        with jobfit_tab:
            st.subheader("Job Fit Suggestions")
            st.write(res)

if run_questions:
    res = run_query(interview_prompt)
    if res:
        with interview_tab:
            st.subheader("Interview Questions")
            st.write(res)
