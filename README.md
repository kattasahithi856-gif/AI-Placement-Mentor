# 🤖 AI Placement Mentor

AI Placement Mentor is an AI-powered web application that helps students prepare for placements by providing personalized career guidance.

The application can analyze resumes, generate career roadmaps, suggest interview questions, recommend projects, and match users with suitable companies based on their skills and career goals.

The Resume Analysis feature uses **Retrieval-Augmented Generation (RAG)** with **LangChain**, **FAISS**, **HuggingFace Embeddings**, and the **Gemini API** to provide more relevant and personalized feedback.

---

## 📸 Application Preview

### Home Page

![Home Page](screenshots/HomePage.png)

### Resume Analysis

![Resume Analysis](screenshots/ResumeAnalysis.png)

---

##  Features

- Resume Analysis using RAG
- ATS Score Estimation
- Resume Strengths & Weaknesses
- Missing Skills Detection
- Resume Improvement Suggestions
- Career Roadmap Generator
- Interview Question Generator
- Project Recommendations
- Company Matcher

---

##  Tech Stack

- Python
- Flask
- HTML
- CSS
- JavaScript
- Google Gemini API
- LangChain
- FAISS
- HuggingFace Embeddings
- PyPDF

---

##  Project Structure

```
AI_Placement_Mentor
│
├── agents
├── rag
├── static
├── templates
├── screenshots
├── uploads
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

---

##  How to Run

1. Clone the repository.
2. Create a virtual environment.
3. Install the dependencies.

```
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key.

```
GEMINI_API_KEY=your_api_key
```

5. Run the project.

```
python app.py
```

6. Open:

```
http://127.0.0.1:5000
```

---

##  Future Improvements

- Resume & Job Description Matching
- User Authentication
- Resume Chatbot
- Cloud Deployment
- Multiple Resume Comparison

---

 Author

Sahithi Katta

B.Tech Computer Science and Engineering  
SASTRA University