from crewai import Task
from agents.job_analyzer_agent import job_analyzer_agent

def create_job_analysis_task(job_description):
    return Task(
        description=(
            "Analyze the job description and return ONLY valid JSON "
            "in the following format:\n\n"
            "{\n"
            '  "required_skills": [],\n'
            '  "tools_and_technologies": [],\n'
            '  "experience_level": "",\n'
            '  "key_responsibilities": [],\n'
            '  "job_match_score": 0\n'
            "}\n\n"
            f"Job Description:\n{job_description}"
        ),
        agent=job_analyzer_agent,
        expected_output="Valid JSON only. No explanation text."
    )
