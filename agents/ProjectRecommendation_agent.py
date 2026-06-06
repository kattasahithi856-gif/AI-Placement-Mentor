import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import client

def run_projectrecommendation_agent():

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

    prompt=f"""
    YOu are an expert Placement mentor.
    Student has skills like {skills}
    Goal of the student is {goal}

    You need to recommend projects to the student to make the resume stand out

    The projects should be
    - Beginner Projects
    -Intermediate Projects
    -Adavanced Projects
    -Project Description
    """

    response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt

    )

    print("PROJECT RECOMMENDATIONS")
    print(response.text)

    


