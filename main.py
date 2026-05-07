import json
import time
import re
from crewai import Crew
from Tasks.job_analysis_task import create_job_analysis_task
from Tasks.resume_generation_task import create_resume_generation_task
from Tasks.messaging_task import create_messaging_task
from utils.save_output import save_json

def safe_load_json(task_output, label):
    try:
        if not task_output:
            print(f"Warning: Output for {label} is empty/None.")
            return {}
            
        # Access the raw output string
        raw_output = getattr(task_output, 'raw', str(task_output))
        text_content = str(raw_output)

        # Attempt to find JSON structure { ... }
        match = re.search(r'\{.*\}', text_content, re.DOTALL)
        if match:
            text_content = match.group(0)
        else:
            # If no curly braces found, try cleaning markdown only
            text_content = text_content.replace('```json', '').replace('```', '').strip()
            
        print(f"Parsing JSON for {label}...")
        return json.loads(text_content)
    except Exception as e:
        print(f"Error parsing JSON for {label}: {e}")
        # Print a snippet of the raw output for debugging
        print(f"Raw output snippet: {text_content[:200]}...")
        return {}

def run_crew_workflow(job_desc: str):
    print("Setting up tasks and agents...")
    # 1. Job Analysis
    job_task = create_job_analysis_task(job_desc)

    # 2. Resume Generation (depends on Job Analysis)
    resume_task = create_resume_generation_task(context=[job_task])

    # 3. Messaging (depends on Job Analysis and Resume)
    message_task = create_messaging_task(context=[job_task, resume_task])

    # --- Assemble Crew ---
    crew = Crew(
        agents=[
            job_task.agent,
            resume_task.agent,
            message_task.agent
        ],
        tasks=[
            job_task,
            resume_task,
            message_task
        ],
        verbose=True,
        max_rpm=10
    )

    print("Kickoff! Starting the crew...")
    try:
        result = crew.kickoff()
        print("Crew execution completed.")
    except Exception as e:
        print(f"Crew Execution Failed: {e}")
        # We continue to try to save whatever partial results we have

    # --- Process and Save Outputs ---
    job_json = safe_load_json(job_task.output, "job_analysis")
    resume_json = safe_load_json(resume_task.output, "resume")
    message_json = safe_load_json(message_task.output, "messages")

    save_json(job_json, "job_analysis")
    save_json(resume_json, "resume")
    save_json(message_json, "messages")
    
    return job_json, resume_json, message_json

if __name__ == "__main__":
    sample_job = """
    Machine Learning Engineer – Internship
    Data Hatch | Remote | 3–6 Months
    """
    run_crew_workflow(sample_job)
    print("All processing complete.")

