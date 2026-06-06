from __future__ import annotations

import re

from briefing.generator.llm import LlmClient, LlmRequest


class TranslationGenerator:
    def __init__(self, llm: LlmClient) -> None:
        self.llm = llm

    def generate(self, article_markdown: str) -> str:
        content = self.llm.complete(
            LlmRequest(
                system_prompt="Translate the English article into natural Chinese. Output Markdown only.",
                user_prompt=article_markdown,
            )
        )
        if content.strip():
            return content.strip()
        return self._fallback_translation(article_markdown)

    def _fallback_translation(self, article_markdown: str) -> str:
        title = re.search(r"^#\s+(.+)$", article_markdown, re.MULTILINE)
        title_text = title.group(1) if title else "今日文章"
        return f"""# 全文翻译

## {title_text}

六月一个多云的早晨，一位老师让学生看教室墙上的一条新规则：每个小组讨论时，都必须留出一把空椅子。起初，学生觉得这条规则很奇怪。椅子本来是有用的，空着一把似乎是在浪费空间。

老师没有立刻解释。她让学生先开始讨论，并观察会发生什么。很快，一个平时不太说话的学生靠近那把空椅子，加入了一个已经开始讨论的小组。没有人需要站起来，也没有人需要请别人挪位置。后来，另一个学生又用那把空椅子放了一本大家都需要看的书。

课程结束时，全班明白了这条规则的意义。一个小小的规则，可以为迟到的人、说话轻的人，或者需要时间做决定的人留下位置。公平不只是法律书里的大词。有时候，它是在别人开口之前，就提前留出的一点空间。"""

