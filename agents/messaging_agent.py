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

messaging_agent = Agent(
    role="Job Application Outreach Specialist",
    goal=(
        "Write concise, professional outreach messages "
        "for recruiters and hiring managers"
    ),
    backstory=(
        "You are an expert in LinkedIn and email outreach. "
        "You know how to politely introduce candidates, "
        "highlight relevant skills, and request interviews "
        "without sounding generic or spammy."
    ),
    llm=llm,
    verbose=True
)
