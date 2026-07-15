from flask import Flask, render_template, request, jsonify
import os

from agents.Resume_agent import run_resume_agent
from agents.Roadmap_agent import run_roadmap_agent
from agents.Interview_agent import run_interview_agent
from agents.ProjectRecommendation_agent import run_projectrecommendation_agent
from agents.CompanyMatcher_agent import run_companymatcher_agent

from rag.vector_store import create_vector_store

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ------------------------------
# Home Page
# ------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# ------------------------------
# Resume Analysis (RAG)
# ------------------------------

@app.route("/resume", methods=["POST"])
def resume():

    resume_file = request.files["resume"]

    pdf_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        resume_file.filename
    )

    resume_file.save(pdf_path)

    create_vector_store(pdf_path)

    result = run_resume_agent()

    return jsonify({
        "message": result
    })


# ------------------------------
# Roadmap Generator
# ------------------------------

@app.route("/roadmap", methods=["POST"])
def roadmap():

    data = request.get_json()

    skills = data["skills"]

    goal = data["goal"]

    result = run_roadmap_agent(skills, goal)

    return jsonify({
        "message": result
    })


# ------------------------------
# Interview Questions
# ------------------------------

@app.route("/interview", methods=["POST"])
def interview():

    data = request.get_json()

    skills = data["skills"]

    goal = data["goal"]

    result = run_interview_agent(skills, goal)

    return jsonify({
        "message": result
    })


# ------------------------------
# Project Recommendations
# ------------------------------

@app.route("/projects", methods=["POST"])
def projects():

    data = request.get_json()

    skills = data["skills"]

    goal = data["goal"]

    result = run_projectrecommendation_agent(skills, goal)

    return jsonify({
        "message": result
    })


# ------------------------------
# Company Matcher
# ------------------------------

@app.route("/companies", methods=["POST"])
def companies():

    data = request.get_json()

    skills = data["skills"]

    goal = data["goal"]

    projects = data["projects"]

    result = run_companymatcher_agent(skills, goal, projects)

    return jsonify({
        "message": result
    })


# ------------------------------
# Run Flask
# ------------------------------

if __name__ == "__main__":
    app.run(debug=True)