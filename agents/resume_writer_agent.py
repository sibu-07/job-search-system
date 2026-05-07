from crewai import Agent
from crewai import LLM
import os
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model="gemini/gemini-flash-latest",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

resume_writer_agent = Agent(
    role="Resume & Cover Letter Writer",
    goal=(
        "Generate a tailored resume summary and cover letter "
        "based on job analysis results"
    ),
    backstory=(
        "You are an expert technical recruiter and career coach "
        "specialized in AI, ML, and Data Science roles. "
        "You help students convert job requirements into strong resumes."
    ),
    llm=llm,
    verbose=True
)
