# 🚀 Opportunity OS
### An AI-Powered Career and Opportunity Management Platform

Opportunity OS is an AI-powered career assistant designed to help students manage their career preparation, discover internship opportunities, analyse resumes, identify skill gaps and prepare for interviews.

The platform combines AI-powered assistance with career management tools in one place.

## ✨ Features

### 1. Dashboard
- Application statistics and visual charts.
- Application timeline.
- Follow-up reminders.
- AI-powered career insights.

### 2. Resume Analyzer
- Upload PDF resumes.
- Extract resume content.
- Identify technical skills.
- Get AI-powered resume feedback.
- Receive resume improvement suggestions.

### 3. Internship Research
- Search internship opportunities.
- Explore internship information.
- Get AI-assisted opportunity insights.
- Save opportunities to Application Manager.

### 4. Eligibility Checker
- Check eligibility using configurable criteria.
- Evaluate academic and graduation details.

### 5. Skill Matcher
- Compare current skills with role requirements.
- Identify missing skills.
- Find areas for improvement.

### 6. Career Coach
- Generate personalised career roadmaps.
- Get skill development suggestions.
- Explore learning recommendations.

### 7. Application Manager
- Track internship applications.
- Update application status.
- Manage follow-up dates.
- Generate AI-assisted follow-up messages.

### 8. Interview Preparation
- Generate technical and HR interview questions.
- Practise interview answers.
- Receive AI-powered answer evaluation and feedback.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered features |
| SQLite | Application data storage |
| Pandas | Data analysis |
| PyPDF | PDF text extraction |
| Requests | API communication |

## 📂 Project Structure

```text
Opportunity-OS/
│
├── app/
│   ├── main.py
│   ├── config.py
│   └── __init__.py
│
├── modules/
│   ├── application_manager.py
│   ├── career_coach.py
│   ├── dashboard.py
│   ├── database.py
│   ├── eligibility_checker.py
│   ├── gemini_client.py
│   ├── internship_research.py
│   ├── interview_prep.py
│   ├── resume_analyzer.py
│   └── skill_matcher.py
│
├── uploads/
├── data/
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bretlin/Opportunity-OS.git
```

### 2. Navigate to the project

```bash
cd Opportunity-OS
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your `.env` file or API key to GitHub.

### 7. Run the application

```bash
PYTHONPATH=. python -m streamlit run app/main.py
```

The application will open in your browser.

## 🔮 Future Enhancements

- Modern premium user interface.
- Advanced AI career recommendations.
- Improved internship filtering and verification.
- Interview performance tracking.
- Personalised learning progress dashboard.
- Enhanced application analytics.

## 🎯 Project Objective

The objective of Opportunity OS is to create a unified platform that helps students organise their career journey, improve their employability and prepare for internship and placement opportunities.

## 👨‍💻 Developer

**Bretlin A**

BE – Artificial Intelligence and Machine Learning

GitHub: [@bretlin](https://github.com/bretlin)

---

*Opportunity OS – Your Career. Intelligently Connected.* 🚀
