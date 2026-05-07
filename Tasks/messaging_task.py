from crewai import Task
from agents.messaging_agent import messaging_agent

def create_messaging_task(context):
    return Task(
        description=(
            "Using the job analysis and resume provided in the context, "
            "return ONLY valid JSON in this format:\n\n"
            "{\n"
            '  "linkedin_message": "",\n'
            '  "cold_email": ""\n'
            "}\n"
        ),
        agent=messaging_agent,
        context=context,
        expected_output="Strict JSON only."
    )
