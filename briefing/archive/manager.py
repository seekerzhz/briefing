from __future__ import annotations

import shutil
from pathlib import Path

from briefing.config import Settings
from briefing.models import Issue, IssueArtifacts


class ArchiveManager:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def issue_dir(self, issue: Issue) -> Path:
        return self.settings.paths.archive / str(issue.date.year) / issue.date.isoformat()

    def save_issue(self, issue: Issue, html: str, tex: str, pdf_path: Path | None) -> IssueArtifacts:
        archive_dir = self.issue_dir(issue)
        archive_dir.mkdir(parents=True, exist_ok=True)

        article_path = archive_dir / "article.md"
        translation_path = archive_dir / "translation.md"
        analysis_path = archive_dir / "analysis.md"
        html_path = archive_dir / "article.html"
        tex_path = archive_dir / "article.tex"
        final_pdf_path = archive_dir / "article.pdf"

        article_path.write_text(issue.article_markdown, encoding="utf-8")
        translation_path.write_text(issue.translation_markdown, encoding="utf-8")
        analysis_path.write_text(issue.analysis_markdown, encoding="utf-8")
        html_path.write_text(html, encoding="utf-8")
        tex_path.write_text(tex, encoding="utf-8")

        saved_pdf = None
        if pdf_path and pdf_path.exists():
            if pdf_path.resolve() != final_pdf_path.resolve():
                shutil.copy2(pdf_path, final_pdf_path)
            saved_pdf = final_pdf_path

        return IssueArtifacts(
            issue=issue,
            archive_dir=archive_dir,
            article_path=article_path,
            translation_path=translation_path,
            analysis_path=analysis_path,
            html_path=html_path,
            tex_path=tex_path,
            pdf_path=saved_pdf,
        )

