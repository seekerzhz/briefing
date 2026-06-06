from __future__ import annotations

import html
import markdown
import re


class MarkdownParser:
    def to_html(self, markdown_text: str) -> str:
        return markdown.markdown(
            markdown_text,
            extensions=["extra", "sane_lists"],
            output_format="html5",
        )

    def to_analysis_html(self, markdown_text: str) -> str:
        cards = self._analysis_cards(markdown_text)
        if not cards:
            return self.to_html(markdown_text)

        output: list[str] = []
        for card in cards:
            output.append('<article class="sentence-card">')
            output.append(f'<div class="sentence-number">{html.escape(card["number"])}</div>')
            if card.get("原句"):
                output.append(f'<div class="sentence-original">{self._inline_md(card["原句"])}</div>')
            if card.get("全句手译"):
                output.append(f'<div class="sentence-translation">{self._inline_md(card["全句手译"])}</div>')
            for title, label in (
                ("词汇注释", "Vocabulary"),
                ("结构切分", "Structure"),
                ("结构解读", "Explanation"),
            ):
                if card.get(title):
                    output.append('<div class="analysis-block">')
                    output.append(f'<div class="analysis-label">{label}</div>')
                    output.append(f'<div class="analysis-content">{self.to_html(card[title])}</div>')
                    output.append("</div>")
            output.append("</article>")
        return "\n".join(output)

    def _analysis_cards(self, markdown_text: str) -> list[dict[str, str]]:
        parts = re.split(r"^##\s+", markdown_text, flags=re.MULTILINE)
        cards: list[dict[str, str]] = []
        for part in parts[1:]:
            lines = part.strip().splitlines()
            if not lines:
                continue
            number = lines[0].strip()
            body = "\n".join(lines[1:]).strip()
            sections = re.split(r"^###\s+", body, flags=re.MULTILINE)
            card: dict[str, str] = {"number": number}
            for section in sections[1:]:
                section_lines = section.strip().splitlines()
                if not section_lines:
                    continue
                title = section_lines[0].strip()
                content = "\n".join(section_lines[1:]).strip()
                card[title] = content
            cards.append(card)
        return cards

    def _inline_md(self, value: str) -> str:
        rendered = self.to_html(value)
        match = re.fullmatch(r"<p>(.*)</p>", rendered, flags=re.DOTALL)
        return match.group(1) if match else rendered
