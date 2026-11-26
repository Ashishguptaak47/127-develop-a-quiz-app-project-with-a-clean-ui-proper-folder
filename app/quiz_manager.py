import json
import random
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from app.models import Question


class QuizManager:
    def __init__(self, data_path: Optional[Path] = None):
        if data_path is None:
            data_path = Path(__file__).parent / "data" / "questions.json"
        self.data_path = data_path
        self.questions: Dict[int, Question] = {}
        self.load_questions()

    def load_questions(self) -> None:
        if not self.data_path.exists():
            self.questions = {}
            return
        with open(self.data_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            self.questions = {
                item["id"]: Question(**item) for item in data
            }

    def get_categories(self) -> List[Dict[str, any]]:
        counts: Dict[str, int] = {}
        for q in self.questions.values():
            counts[q.category] = counts.get(q.category, 0) + 1
        return [{"name": cat, "count": count} for cat, count in sorted(counts.items())]

    def get_quiz_questions(self, category: Optional[str] = None, count: int = 5) -> List[Question]:
        candidates = list(self.questions.values())
        if category and category.lower() != "all":
            candidates = [q for q in candidates if q.category.lower() == category.lower()]
        
        sample_size = min(len(candidates), max(1, count))
        return random.sample(candidates, sample_size)

    def grade_submission(self, user_answers: Dict[str, int]) -> Dict[str, any]:
        total = len(user_answers)
        correct = 0
        breakdown = []

        for q_id_str, selected_idx in user_answers.items():
            try:
                qid = int(q_id_str)
            except ValueError:
                continue

            question = self.questions.get(qid)
            if not question:
                continue

            is_correct = (selected_idx == question.correct_index)
            if is_correct:
                correct += 1

            breakdown.append({
                "id": question.id,
                "question": question.question,
                "selected": selected_idx,
                "selected_text": question.options[selected_idx] if 0 <= selected_idx < len(question.options) else "None",
                "correct": question.correct_index,
                "correct_text": question.options[question.correct_index],
                "is_correct": is_correct,
                "explanation": question.explanation
            })

        percentage = round((correct / total * 100), 1) if total > 0 else 0.0
        return {
            "total": total,
            "correct": correct,
            "score_percentage": percentage,
            "breakdown": breakdown
        }
