from __future__ import annotations

from datetime import date

from briefing.config import Settings
from briefing.generator.llm import LlmClient, LlmRequest
from briefing.models import Topic


class ArticleGenerator:
    def __init__(self, settings: Settings, llm: LlmClient) -> None:
        self.settings = settings
        self.llm = llm

    def generate(self, topic: Topic, issue_date: date) -> str:
        prompt = self._prompt(topic)
        content = self.llm.complete(prompt)
        if content.strip():
            return content.strip()
        return self._fallback_article(topic, issue_date)

    def _prompt(self, topic: Topic) -> LlmRequest:
        return LlmRequest(
            system_prompt=(
                "You write calm, editorial English reading passages for Chinese learners. "
                "Output Markdown only."
            ),
            user_prompt=(
                f"Topic: {topic.title}\n"
                f"Category: {topic.category}\n"
                f"Angle: {topic.angle}\n"
                f"Length: {self.settings.content.min_words}-{self.settings.content.max_words} words\n"
                f"Style: {self.settings.content.style}"
            ),
        )

    def _fallback_article(self, topic: Topic, issue_date: date) -> str:
        return f"""# {topic.title}

On a cloudy morning in June, a teacher asked her students to look at a new rule on the classroom wall. It said that every group must leave one chair empty during discussion. At first, the students thought the rule was strange. A chair was useful, and an empty chair seemed like a waste of space.

The teacher did not explain it immediately. She asked them to begin their work and notice what happened. Soon, one quiet student moved closer to the empty chair and joined a group that had already started. No one had to stand up or ask others to move. Later, another student used the empty chair to place a book that everyone needed to see.

By the end of the lesson, the class understood the point. A small rule can make room for people who arrive late, speak softly, or need time to decide. Fairness is not only a big word in a law book. Sometimes it is a simple space kept open before anyone asks for it.

_{issue_date.isoformat()} · {topic.category}_"""

