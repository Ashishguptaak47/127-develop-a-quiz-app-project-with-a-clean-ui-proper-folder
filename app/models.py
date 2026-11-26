from dataclasses import dataclass, asdict
from typing import List, Dict, Any

@dataclass
class Question:
    id: int
    category: str
    question: str
    options: List[str]
    correct_index: int
    explanation: str

    def to_public_dict(self) -> Dict[str, Any]:
        """Return question data without revealing the correct answer."""
        return {
            "id": self.id,
            "category": self.category,
            "question": self.question,
            "options": self.options
        }

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
