from crewai import Task
from agents.resume_writer_agent import resume_writer_agent

def create_resume_generation_task(context):
    return Task(
        description=(
            "Using the job analysis provided in the context, return ONLY valid JSON "
            "in this format:\n\n"
            "{\n"
            '  "resume_summary": [],\n'
            '  "cover_letter": ""\n'
            "}\n"
        ),
        agent=resume_writer_agent,
        context=context,
        expected_output="Valid JSON only. No markdown."
    )
