from __future__ import annotations

from jinja2 import Environment, FileSystemLoader, select_autoescape

from briefing.config import Settings
from briefing.models import Issue
from briefing.parser.markdown_parser import MarkdownParser


class HtmlRenderer:
    def __init__(self, settings: Settings, parser: MarkdownParser) -> None:
        self.settings = settings
        self.parser = parser
        self.env = Environment(
            loader=FileSystemLoader(settings.paths.templates),
            autoescape=select_autoescape(["html", "xml", "j2"]),
        )

    def render(self, issue: Issue) -> str:
        template = self.env.get_template("email.html.j2")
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
            article_html=self.parser.to_html(issue.article_markdown),
            translation_html=self.parser.to_html(issue.translation_markdown),
            analysis_html=self.parser.to_analysis_html(issue.analysis_markdown),
            issue_number=issue.date.strftime("%Y%m%d"),
            word_count=word_count,
            read_time=max(1, round(word_count / 45)),
        )
