from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
import requests
import PyPDF2

app = Flask(__name__)
CORS(app)

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "mistralai/mixtral-8x7b-instruct"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text(file_storage):
    filename = file_storage.filename
    ext = os.path.splitext(filename)[1].lower()
    if ext == ".pdf":
        reader = PyPDF2.PdfReader(file_storage)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    else:
        return file_storage.read().decode("utf-8", errors="ignore")

def ask_openrouter(prompt):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }

    response = requests.post(OPENROUTER_API_URL, headers=headers, json=payload)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"message": "HireSync server is running! 🚀"}), 200

@app.route("/compare", methods=["POST"])
def compare_resume_jd():
    try:
        resume = request.files.get("resume")
        jobdesc = request.files.get("jobdesc")

        if not resume or not jobdesc:
            return jsonify({"error": "Both resume and job description are required"}), 400

        resume_text = extract_text(resume)
        jd_text = extract_text(jobdesc)

        prompt = f"""
You are a job interview assistant.

Compare the following RESUME and JOB DESCRIPTION. 
Provide the following:
✅ Skill match percentage  
🛠 Missing skills  
📈 Recommendations to improve resume  
💬 Final comment on suitability

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}
"""

        result = ask_openrouter(prompt)
        return jsonify({"message": result}), 200

    except Exception as e:
        print("❌ Error in /compare:", e)
        return jsonify({"error": str(e)}), 500

@app.route("/generate_questions", methods=["POST"])
def generate_questions():
    try:
        resume = request.files.get("resume")
        jobdesc = request.files.get("jobdesc")

        if not resume or not jobdesc:
            return jsonify({"error": "Both resume and job description are required"}), 400

        resume_text = extract_text(resume)
        jd_text = extract_text(jobdesc)

        prompt = f"""
You're an AI interview coach. Based on the resume and job description below,
generate 5 smart and challenging interview questions to assess this candidate.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}
"""

        result = ask_openrouter(prompt)
        return jsonify({"questions": result}), 200

    except Exception as e:
        print("❌ Error in /generate_questions:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
