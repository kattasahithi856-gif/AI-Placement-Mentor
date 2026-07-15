import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import client
def run_companymatcher_agent(skills,goal,projects):
    

   

    prompt=f"""
    You are an expert AI Placement Mentor
    You need to give matching compainies to student's skills , projects and role.
    Student has skills like {skills} and student's goal is {goal}.
    Student has projects {projects}

    Display companies like 
    - Product based companies
    -Service based companies
    """
    response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text