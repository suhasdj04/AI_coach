from flask import Flask, render_template, request, jsonify
import requests
import random

app = Flask(__name__)

questions = [
    "What is Python?",
    "Explain Object Oriented Programming.",
    "What is Machine Learning?",
    "Difference between List and Tuple?",
    "What is DBMS?",
    "What is a Primary Key?",
    "Explain Inheritance.",
    "What is a REST API?",
    "Difference between SQL and NoSQL?",
    "What is Deep Learning?"
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_question')
def get_question():
    return jsonify({
        "question": random.choice(questions)
    })

@app.route('/evaluate', methods=['POST'])
def evaluate():

    data = request.json

    question = data['question']
    answer = data['answer']

    prompt = f"""
You are an expert technical interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer and provide:

1. Score out of 10
2. Strengths
3. Weaknesses
4. Correct Answer
5. Suggestions for Improvement
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        feedback = response.json()["response"]

        return jsonify({
            "feedback": feedback
        })

    except Exception as e:
        return jsonify({
            "feedback": f"Error: {str(e)}"
        })

if __name__ == "__main__":
    app.run(debug=True)