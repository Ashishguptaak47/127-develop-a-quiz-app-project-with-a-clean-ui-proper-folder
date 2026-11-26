from flask import Flask, render_template, request, jsonify
from app.quiz_manager import QuizManager

def create_app(test_config=None):
    app = Flask(__name__)
    quiz_manager = QuizManager()

    if test_config:
        app.config.update(test_config)

    @app.route("/")
    def index():
        categories = quiz_manager.get_categories()
        total_questions = len(quiz_manager.questions)
        return render_template("index.html", categories=categories, total_questions=total_questions)

    @app.route("/quiz")
    def quiz_page():
        return render_template("quiz.html")

    @app.route("/api/categories")
    def api_categories():
        return jsonify(quiz_manager.get_categories())

    @app.route("/api/questions")
    def api_questions():
        category = request.args.get("category", "All")
        count = request.args.get("count", default=5, type=int)
        questions = quiz_manager.get_quiz_questions(category, count)
        return jsonify([q.to_public_dict() for q in questions])

    @app.route("/api/submit", methods=["POST"])
    def api_submit():
        data = request.get_json(silent=True) or {}
        user_answers = data.get("answers", {})
        results = quiz_manager.grade_submission(user_answers)
        return jsonify(results)

    return app
