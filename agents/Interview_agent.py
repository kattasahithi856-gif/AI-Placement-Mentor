import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import client
def run_interview_agent():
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

  prompt=f"""
    You are an expert Placement Mentor. 
    The student already know above listed {skills} and 
    the goal of the student is {goal}

    You have to Provide these
      - Technical Questions(5)
      -DSA Questions(5)
      -AI/LLM Questions(5)
      -HR Questions(2)

      -Model Answers
      -Interview Readiness Score   """ 
  response=client.models.generate_content(
      model="gemini-2.5-flash",
      contents=prompt
      
    ) 

  print("INTERVIEW REPORT")
  print(response.text)

  