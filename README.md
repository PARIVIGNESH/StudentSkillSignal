# 🚀 Student Skill Signal

A Django-based web application that analyzes a GitHub profile and calculates a **Skill Index Score** based on:

- ⭐ Stars
- 🍴 Forks
- 📁 Repository Count
- 📅 Account Age
- 🌍 Language Usage Percentage
- 🔐 Private Repository Support (via Personal Access Token)

---

## 🔥 Features

✅ Public GitHub Profile Analysis  
✅ Private Repository Access (PAT Supported)  
✅ Skill Index Calculation  
✅ Language Usage Pie Chart  
✅ Contribution Bar Graph  
✅ Leaderboard System  
✅ Modern Glassmorphism UI  
✅ Responsive Design  

---

## 🛠 Tech Stack

- Python 3
- Django
- SQLite
- Tailwind CSS
- Chart.js
- GitHub REST API

---

## 📊 How Skill Index is Calculated

Skill Index Formula:

---

## 🔐 Private Repository Access

To access private repositories:

1. Generate a GitHub Personal Access Token
2. Enable `repo` permission
3. Paste it in the dashboard

---

## 🚀 How to Run Locally

```bash
git clone https://github.com/YOUR_USERNAME/StudentSkillSignal.git
cd StudentSkillSignal
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
