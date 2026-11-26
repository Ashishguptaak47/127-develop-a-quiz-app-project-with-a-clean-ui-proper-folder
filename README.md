# Clean Quiz App

A modern, responsive Quiz Application built with Python (Flask) and a clean, responsive CSS user interface.

## Features
- **Multi-category Question Bank**: Choose from Python, Web Development, and Computer Science.
- **Configurable Rounds**: Select question counts per session.
- **Interactive Quiz Interface**: Timed question progression, smooth card animations, and live progress tracker.
- **Server-Side Grading**: Answers are validated securely on the backend with explanations provided upon completion.
- **Detailed Results Dashboard**: Comprehensive breakdown of score, percentage, correct answers, and explanations.
- **RESTful API**: Clean separation of frontend UI and quiz engine endpoints.

## Project Structure
```text
.
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── quiz_manager.py
│   ├── data/
│   │   └── questions.json
│   ├── static/
│   │   ├── css/style.css
│   │   └── js/quiz.js
│   └── templates/
│       ├── base.html
│       ├── index.html
│       └── quiz.html
├── tests/
│   └── test_main.py
├── main.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python main.py
```
Open [http://localhost:5000](http://localhost:5000) in your web browser.

### 3. Run Tests
```bash
pytest
```
