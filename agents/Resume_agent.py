import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import client
from rag.rag_pipeline import retrieve_context


def run_resume_agent():

    question = """
    Analyze this resume and provide:

    1. ATS Score (out of 100)
    2. Strengths
    3. Weaknesses
    4. Missing Skills
    5. Resume Improvements
    6. Suitable Roles
    7. Interview Readiness Score
    8. Final Verdict
    """

    context = retrieve_context(question)

    prompt = f"""
    You are an expert ATS Resume Reviewer and Placement Mentor.

    Resume Context:
    {context}

    User Request:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text