from flask import Flask, render_template, request
import google.generativeai as genai
import PyPDF2
import json
import re
import io
import os
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

app = Flask(__name__)

def extract_text(file):
    reader = PyPDF2.PdfReader(io.BytesIO(file.read()))
    return "\n".join(page.extract_text() for page in reader.pages).strip()

def analyze(api_key, resume_text, job_desc):
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash-lite")

    jd_block = f"Job Description:\n{job_desc}" if job_desc else "No job description. Set match_score to null."

    prompt = f"""
You are an ATS expert. Analyze this resume and reply ONLY with valid JSON, no markdown.

Resume:
{resume_text}

{jd_block}

Return this exact JSON:
{{
  "ats_score": <0-100>,
  "match_score": <0-100 or null>,
  "verdict": "<Excellent|Good|Average|Needs Improvement>",
  "summary": "<2-3 sentences>",
  "experience_level": "<Entry|Mid|Senior|Executive>",
  "strengths": ["...", "...", "..."],
  "weaknesses": ["...", "...", "..."],
  "skills_found": ["...", "..."],
  "skills_missing": ["...", "..."],
  "improvements": [
    {{"section": "<n>", "tip": "<advice>"}},
    {{"section": "<n>", "tip": "<advice>"}},
    {{"section": "<n>", "tip": "<advice>"}}
  ]
}}
"""
    response = model.generate_content(prompt)
    raw = re.sub(r"```json|```", "", response.text).strip()
    return json.loads(raw)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error  = None
    key_from_env = bool(GEMINI_API_KEY)

    if request.method == "POST":
        api_key  = request.form.get("api_key", "").strip() or GEMINI_API_KEY
        job_desc = request.form.get("job_desc", "").strip()
        file     = request.files.get("resume")

        if not api_key:
            error = "Please enter your Gemini API key."
        elif not file or not file.filename.endswith(".pdf"):
            error = "Please upload a PDF file."
        else:
            try:
                text = extract_text(file)
                if not text:
                    error = "Could not extract text from PDF. Make sure it is not a scanned image."
                else:
                    result = analyze(api_key, text, job_desc)
            except json.JSONDecodeError:
                error = "Gemini returned an unexpected response. Please try again."
            except Exception as e:
                error = str(e)

    return render_template("index.html", result=result, error=error, key_from_env=key_from_env)

if __name__ == "__main__":
    app.run(debug=True)
