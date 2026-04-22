# 🎓 Student Result Management System

A full-stack web app built with Django to manage student results.

## 🚀 Setup Instructions

### 1. Clone the repository
git clone <your-repo-url>
cd student-result-system

### 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

### 3. Install dependencies
pip install django

### 4. Run migrations
python manage.py makemigrations
python manage.py migrate

### 5. Create admin user
python manage.py createsuperuser

### 6. Run the server
python manage.py runserver

### 7. Open in browser
http://127.0.0.1:8000

## 🛠️ Built With
- Django
- SQLite
- Chart.js
- HTML/CSS/JS

## ✨ Features
- Login system
- Add students with subject marks
- Auto grade calculation
- Dashboard with charts
- Search students
- Delete students