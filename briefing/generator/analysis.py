from __future__ import annotations

import re

from briefing.generator.llm import LlmClient, LlmRequest


class SentenceAnalysisGenerator:
    def __init__(self, llm: LlmClient) -> None:
        self.llm = llm

    def generate(self, article_markdown: str) -> str:
        content = self.llm.complete(
            LlmRequest(
                system_prompt=(
                    "Explain sentences for Chinese English learners. Focus on reading difficulty, "
                    "logic, sentence chunks, and translation choices. Output Markdown only."
                ),
                user_prompt=article_markdown,
            )
        )
        if content.strip():
            return content.strip()
        return self._fallback_analysis(article_markdown)

    def _fallback_analysis(self, article_markdown: str) -> str:
        body = re.sub(r"^# .+$", "", article_markdown, count=1, flags=re.MULTILINE)
        body = re.sub(r"_\d{4}-\d{2}-\d{2}.+?_$", "", body, flags=re.MULTILINE).strip()
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", body) if s.strip()]
        sections = ["# 逐句解析"]
        for index, sentence in enumerate(sentences[:10], start=1):
            sections.append(
                f"""## 第{index}句

### 原句

{sentence}

### 全句手译

请在真实 LLM 接入后生成自然中文手译；当前为开发占位。

### 词汇注释

- 关注句中承载动作和逻辑关系的词，而不是孤立背单词。

### 结构切分

- 先找主干，再看时间、地点、原因或补充说明。

### 结构解读

这一句的阅读重点是理解作者如何推进信息：先交代场景，再说明动作或结果。不要急着逐词翻译，先判断句子在段落中的功能。"""
            )
        return "\n\n".join(sections)

