import os
from crewai import Agent
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()


llm = LLM(
    model="gemini/gemini-flash-latest",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

job_analyzer_agent = Agent(
    role="Job Description Analyst",
    goal=(
        "Analyze job descriptions and extract required skills, "
        "experience level, responsibilities, and job-fit insights"
    ),
    backstory=(
        "You are an expert technical recruiter with deep knowledge "
        "of software, AI, and data science roles in the Indian job market."
    ),
    llm=llm,
    verbose=True
)
