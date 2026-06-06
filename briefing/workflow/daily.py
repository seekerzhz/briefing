from __future__ import annotations

from datetime import date

from briefing.archive.manager import ArchiveManager
from briefing.compiler.pdf_compiler import PDFCompiler
from briefing.config import Settings
from briefing.generator.analysis import SentenceAnalysisGenerator
from briefing.generator.article import ArticleGenerator
from briefing.generator.llm import build_llm_client
from briefing.generator.translation import TranslationGenerator
from briefing.mail.sender import MailSender
from briefing.models import Issue, IssueArtifacts
from briefing.parser.markdown_parser import MarkdownParser
from briefing.planner.topic_planner import TopicPlanner
from briefing.renderer.html_renderer import HtmlRenderer
from briefing.renderer.latex_renderer import LatexRenderer


class DailyBriefingWorkflow:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        llm = build_llm_client(settings)
        parser = MarkdownParser()
        self.topic_planner = TopicPlanner()
        self.article_generator = ArticleGenerator(settings, llm)
        self.translation_generator = TranslationGenerator(llm)
        self.analysis_generator = SentenceAnalysisGenerator(llm)
        self.html_renderer = HtmlRenderer(settings, parser)
        self.latex_renderer = LatexRenderer(settings)
        self.pdf_compiler = PDFCompiler(settings)
        self.mail_sender = MailSender(settings)
        self.archive_manager = ArchiveManager(settings)

    def run(self, issue_date: date, send_mail: bool = False) -> IssueArtifacts:
        self._ensure_directories()

        topic = self.topic_planner.plan(issue_date)
        article = self.article_generator.generate(topic, issue_date)
        translation = self.translation_generator.generate(article)
        analysis = self.analysis_generator.generate(article)
        issue = Issue(
            date=issue_date,
            topic=topic,
            article_markdown=article,
            translation_markdown=translation,
            analysis_markdown=analysis,
        )

        html = self.html_renderer.render(issue)
        tex = self.latex_renderer.render(issue)

        workspace_dir = self.settings.paths.workspace / issue_date.isoformat()
        workspace_dir.mkdir(parents=True, exist_ok=True)
        tex_path = workspace_dir / "article.tex"
        tex_path.write_text(tex, encoding="utf-8")
        pdf_path = self.pdf_compiler.compile(tex_path)

        artifacts = self.archive_manager.save_issue(issue, html, tex, pdf_path)
        if send_mail:
            self.mail_sender.send(issue, html, artifacts.pdf_path)
        return artifacts

    def _ensure_directories(self) -> None:
        for path in (
            self.settings.paths.prompts,
            self.settings.paths.examples,
            self.settings.paths.templates,
            self.settings.paths.branding,
            self.settings.paths.archive,
            self.settings.paths.workspace,
        ):
            path.mkdir(parents=True, exist_ok=True)

