from flask import Flask, render_template, request, session
import os

app = Flask(__name__)
app.secret_key = "quiz_secret_key_2024"

questions = [
    {
        "id": 1,
        "question": "What does HTML stand for?",
        "options": ["HyperText Markup Language", "High Text Machine Language", "HyperText Machine Language", "HyperTool Markup Language"],
        "answer": "HyperText Markup Language"
    },
    {
        "id": 2,
        "question": "Which language is primarily used for styling web pages?",
        "options": ["JavaScript", "Python", "CSS", "HTML"],
        "answer": "CSS"
    },
    {
        "id": 3,
        "question": "What does CPU stand for?",
        "options": ["Core Processing Unit", "Central Processing Unit", "Computer Personal Unit", "Central Program Utility"],
        "answer": "Central Processing Unit"
    },
    {
        "id": 4,
        "question": "What is the full form of CI/CD?",
        "options": ["Continuous Integration / Continuous Deployment", "Computer Integration / Computer Deployment", "Code In / Code Deploy", "Continuous Input / Continuous Data"],
        "answer": "Continuous Integration / Continuous Deployment"
    },
    {
        "id": 5,
        "question": "Which tool is used to containerize applications?",
        "options": ["Jenkins", "Git", "Docker", "Linux"],
        "answer": "Docker"
    }
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html", questions=questions, total=len(questions))

@app.route("/submit", methods=["POST"])
def submit():
    score = 0
    results = []
    for q in questions:
        user_answer = request.form.get(f"q{q['id']}")
        correct = user_answer == q["answer"]
        if correct:
            score += 1
        results.append({
            "question": q["question"],
            "user_answer": user_answer or "Not answered",
            "correct_answer": q["answer"],
            "correct": correct
        })
    percentage = (score / len(questions)) * 100
    return render_template("result.html", score=score, total=len(questions), percentage=round(percentage), results=results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
