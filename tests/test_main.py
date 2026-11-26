import pytest
from app import create_app
from app.quiz_manager import QuizManager


@pytest.fixture
def app():
    app = create_app({"TESTING": True})
    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def quiz_manager():
    return QuizManager()


def test_get_categories(quiz_manager):
    categories = quiz_manager.get_categories()
    assert len(categories) > 0
    assert any(cat["name"] == "Python" for cat in categories)


def test_quiz_manager_sample(quiz_manager):
    sample = quiz_manager.get_quiz_questions(category="Python", count=2)
    assert len(sample) <= 2
    for q in sample:
        assert q.category == "Python"


def test_grading(quiz_manager):
    # First question: List vs Tuple (correct is index 1)
    user_answers = {"1": 1, "2": 0}
    results = quiz_manager.grade_submission(user_answers)
    assert results["total"] == 2
    assert results["correct"] == 1
    assert results["score_percentage"] == 50.0
    assert len(results["breakdown"]) == 2


def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"QuizMaster" in response.data


def test_quiz_route(client):
    response = client.get("/quiz?category=Python&count=3")
    assert response.status_code == 200
    assert b"quiz-box" in response.data


def test_api_questions(client):
    response = client.get("/api/questions?category=Python&count=2")
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) <= 2
    if len(data) > 0:
        assert "correct_index" not in data[0]  # Verify answer is masked
        assert "options" in data[0]


def test_api_submit(client):
    payload = {"answers": {"1": 1}}
    response = client.post("/api/submit", json=payload)
    assert response.status_code == 200
    data = response.get_json()
    assert data["correct"] == 1
    assert data["total"] == 1
