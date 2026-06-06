import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import client
def run_resume_agent():
    resume = """
    Name: Sahithi

    Education:
    B.Tech CSE, SASTRA University

    Skills:
    C++, Python, DSA, LangChain, Ollama

    Projects:
    AI Placement Mentor

    Goal:
    AI Engineer

    Certifications:
    AI Agents Course by Vamsi Bhavani
    """

    prompt = f"""
    You are an expert ATS Resume Reviewer, Senior Recruiter and Placement Mentor.

    Analyze the resume and provide:

    1. ATS Score (out of 100)
    2. Strengths
    3. Weaknesses
    4. Missing Skills
    5. Resume Improvements
    6. Suitable Roles
    7. Interview Readiness Score
    8. Final Verdict

    Resume:
    {resume}
    """

    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
    )

    print("RESUME ANALYSIS")
    print("=" * 50)
    print(response.text)

