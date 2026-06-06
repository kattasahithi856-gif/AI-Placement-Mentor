import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import client
# Student Profile
def run_roadmap_agent():
    skills = """
    C++
    Java
    Python
    DSA
    LangChain
    Ollama
    RAG
    """

    goal = "AI Engineer"

    # Prompt
    prompt = f"""
    You are an expert AI Career Mentor and Placement Mentor.

    Student Skills:
    {skills}

    Target Role:
    {goal}

    IMPORTANT RULES:
    - The student already knows all the listed skills.
    - Do NOT recommend learning the same skills again.
    - Focus on AI Agents, LLMs, Advanced RAG, LangGraph, Deployment, and Production AI.
    - Avoid generic beginner roadmaps.
    - Create a practical roadmap.

    Provide:

    1. Current Skill Assessment
    2. Missing Skills
    3. 6-Month Roadmap

    Month 1:
    Topics
    Projects
    Resources

    Month 2:
    Topics
    Projects
    Resources

    Month 3:
    Topics
    Projects
    Resources

    Month 4:
    Topics
    Projects
    Resources

    Month 5:
    Topics
    Projects
    Resources

    Month 6:
    Topics
    Projects
    Resources

    4. Interview Preparation Strategy

    5. Placement Readiness Score (out of 10)

    6. Final Advice
    """

    # Generate Response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    # Print Output
    print("ROADMAP REPORT")
    print("=" * 50)
    print(response.text)

   