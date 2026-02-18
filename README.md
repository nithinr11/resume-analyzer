# 📄 ResumeAI — Gemini Resume Analyzer

An AI-powered resume analyzer built with **Flask** and **Google Gemini**. Upload your resume and get instant ATS analysis, skill gap report, and improvement tips.

![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Flask](https://img.shields.io/badge/Flask-latest-green) ![Gemini](https://img.shields.io/badge/Google-Gemini-orange)

---

## ✨ Features

- 📄 PDF resume upload
- ⚡ ATS Score (0–100)
- 🎯 Job Match Score (when job description is provided)
- 🛠 Skills found & missing
- ✅ Strengths & weaknesses
- 💡 Section-by-section improvement tips
- 🌙 Clean dark UI

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/nithinr11/resume-analyzer.git
cd resume-analyzer
```

### 2. Install dependencies
```bash
pip install flask google-generativeai PyPDF2 python-dotenv
```

### 3. Set up your API key
Get a free Gemini API key at [aistudio.google.com](https://aistudio.google.com/app/apikey)

Create a `.env` file in the project folder:
```
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the app
```bash
python app.py
```

Open your browser at `http://localhost:5000`

---

## 📁 Project Structure

```
resume-analyzer/
├── app.py                  ← Flask backend + Gemini logic
├── templates/
│   └── index.html          ← Frontend UI
├── .env                    ← Your API key (not uploaded to GitHub)
├── .gitignore
└── README.md
```

---

## 🛠 Tech Stack

| Tool | Purpose |
|------|---------|
| Python + Flask | Web server |
| Google Gemini | AI analysis |
| PyPDF2 | PDF text extraction |
| HTML + CSS | Frontend UI |

---

## ⚠️ Note

Never upload your `.env` file to GitHub. It contains your private API key.

---

## 📃 License

MIT — free to use and modify.
