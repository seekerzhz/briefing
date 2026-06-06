from __future__ import annotations

from datetime import date

from briefing.config import load_settings
from briefing.workflow.daily import DailyBriefingWorkflow


def test_daily_workflow_generates_archive(tmp_path):
    root = tmp_path
    (root / "settings.toml").write_text(
        """
[app]
name = "Briefing"
timezone = "Asia/Shanghai"
base_url = "http://localhost:5173"

[content]
level = "stable-intermediate"
min_words = 150
max_words = 250
style = "New Concept English"

[paths]
prompts = "prompts"
examples = "examples"
templates = "templates"
branding = "branding"
archive = "archive"
workspace = "workspace"

[llm]
provider = "mock"
model = "gpt-5"

[pdf]
engine = "xelatex"
enabled = false

[mail]
provider = "smtp"
enabled = false
from_email = "Briefing <briefing@example.com>"
subscribers = []
""",
        encoding="utf-8",
    )
    templates = root / "templates"
    templates.mkdir()
    templates.joinpath("email.html.j2").write_text("<html>{{ issue.topic.title }}</html>", encoding="utf-8")
    templates.joinpath("article.tex.j2").write_text("{{ issue.topic.title | latex }}", encoding="utf-8")

    settings = load_settings(root / "settings.toml", root=root)
    result = DailyBriefingWorkflow(settings).run(date(2026, 6, 4))

    assert result.article_path.exists()
    assert result.translation_path.exists()
    assert result.analysis_path.exists()
    assert result.html_path.exists()
    assert result.pdf_path is None

