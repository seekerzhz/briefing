from __future__ import annotations

import re

from jinja2 import Environment, FileSystemLoader

from briefing.config import Settings
from briefing.models import Issue


LATEX_REPLACEMENTS = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


class LatexRenderer:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.env = Environment(loader=FileSystemLoader(settings.paths.templates), autoescape=False)
        self.env.filters["latex"] = self._escape_latex
        self.env.filters["plain_md"] = self._plain_markdown
        self.env.filters["tex_path"] = self._tex_path

    def render(self, issue: Issue) -> str:
        template = self.env.get_template("article.tex.j2")
        word_count = len(
            [
                word
                for word in issue.article_markdown.replace("\n", " ").split(" ")
                if word and not word.startswith("#") and not word.startswith("_")
            ]
        )
        return template.render(
            app=self.settings.app,
            issue=issue,
            font_dir=self.settings.root / "fonts",
            issue_number=issue.date.strftime("%Y%m%d"),
            word_count=word_count,
            read_time=max(1, round(word_count / 45)),
        )

    def _escape_latex(self, value: str) -> str:
        return "".join(LATEX_REPLACEMENTS.get(char, char) for char in value)

    def _plain_markdown(self, value: str) -> str:
        text = re.sub(r"^#{1,6}\s+", "", value, flags=re.MULTILINE)
        text = re.sub(r"^\s*-\s+", "- ", text, flags=re.MULTILINE)
        text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
        text = re.sub(r"_(.+?)_", r"\1", text)
        return text.strip()

    def _tex_path(self, value: object) -> str:
        return str(value).replace("\\", "/")
