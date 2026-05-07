import streamlit as st
import json
from main import run_crew_workflow
from tools.job_fetcher import fetch_jobs

st.set_page_config(page_title="AI Job Search System", page_icon="💼", layout="wide")

st.title("💼 AI-Powered Job Search System")
st.markdown("Search for live jobs and automate your application process using AI agents!")

# --- 1. Search for Jobs ---
st.subheader("1. Search Job Openings")
col1, col2 = st.columns(2)
with col1:
    role = st.text_input("Job Role", value="Software Engineer")
with col2:
    location = st.text_input("Location", value="India")

if st.button("🔍 Fetch Live Jobs"):
    with st.spinner("Fetching jobs from Adzuna..."):
        try:
            jobs = fetch_jobs(role=role, location=location, results=5)
            st.session_state["jobs"] = jobs
            if jobs:
                st.success(f"Found {len(jobs)} jobs!")
            else:
                st.warning("No jobs found for this search.")
        except Exception as e:
            st.error(f"Error fetching jobs: {e}")

# --- 2. Select Job and Run Agents ---
if "jobs" in st.session_state and st.session_state["jobs"]:
    st.subheader("2. Select a Job & Run AI Agents")
    
    # Create a dict to map selectbox titles to job objects
    job_options = {f"{j['title']} at {j['company']} ({j['location']})": j for j in st.session_state["jobs"]}
    
    selected_job_title = st.selectbox("Choose a job opening:", list(job_options.keys()))
    selected_job = job_options[selected_job_title]
    
    st.markdown(f"**🔗 Apply Link:** [Click here]({selected_job['url']})")
    
    job_description = st.text_area(
        "Job Description (Edit if needed before analyzing):",
        value=selected_job["description"],
        height=200
    )

    # Execution trigger
    if st.button("🚀 Analyze Job & Generate Materials", type="primary"):
        if not job_description.strip():
            st.warning("Please ensure the job description is not empty.")
        else:
            with st.spinner("Agents are analyzing the job, writing the resume, and drafting messages. This may take a minute..."):
                try:
                    # Run the crew workflow
                    full_desc = f"Title: {selected_job['title']}\nCompany: {selected_job['company']}\n\n{job_description}"
                    job_json, resume_json, message_json = run_crew_workflow(full_desc)
                    
                    st.success("✅ Workflow completed successfully!")
                    
                    # Display results in tabs
                    tab1, tab2, tab3 = st.tabs(["📊 Job Analysis", "📄 Resume & Cover Letter", "✉️ Outreach Messages"])
                    
                    with tab1:
                        st.header("Job Analysis Insights")
                        if job_json:
                            st.json(job_json)
                        else:
                            st.error("No valid JSON generated for Job Analysis.")
                            
                    with tab2:
                        st.header("Tailored Resume & Cover Letter")
                        if resume_json:
                            st.subheader("Resume Summary")
                            summary = resume_json.get("resume_summary", [])
                            if isinstance(summary, list):
                                for item in summary:
                                    st.markdown(f"- {item}")
                            else:
                                st.write(summary)
                                
                            st.subheader("Cover Letter")
                            st.text_area("Cover Letter Output", resume_json.get("cover_letter", ""), height=300)
                        else:
                            st.error("No valid JSON generated for Resume.")
                            
                    with tab3:
                        st.header("Outreach Messaging")
                        if message_json:
                            col1, col2 = st.columns(2)
                            with col1:
                                st.subheader("LinkedIn Message")
                                st.text_area("LinkedIn Format", message_json.get("linkedin_message", ""), height=250)
                            with col2:
                                st.subheader("Cold Email")
                                st.text_area("Email Format", message_json.get("cold_email", ""), height=250)
                        else:
                            st.error("No valid JSON generated for Messages.")
                            
                except Exception as e:
                    st.error(f"An error occurred during execution: {e}")
