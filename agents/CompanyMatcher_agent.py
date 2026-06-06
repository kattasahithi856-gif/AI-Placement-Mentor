import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import client
def run_companymatcher_agent():
    skills="""
    C++
    Java
    Python
    DSA
    LangChain
    Ollama
    RAG
    """
    goal="AI Engineer"

    projects="""
    1.AI Placement Mentor
    2. Roadmap Generator using Gemini API
    3.Interview Preparation Agent
    4.Project Recommendation Agent
    5.Resume Analyzer using Gemini
    6.Local LLM Chatbot using Ollama
    """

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

    print("MATCHING COMPANIES")
    print(response.text)
    