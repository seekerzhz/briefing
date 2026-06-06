from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Topic:
    category: str
    title: str
    angle: str


@dataclass(frozen=True)
class Issue:
    date: date
    topic: Topic
    article_markdown: str
    translation_markdown: str
    analysis_markdown: str


@dataclass(frozen=True)
class IssueArtifacts:
    issue: Issue
    archive_dir: Path
    article_path: Path
    translation_path: Path
    analysis_path: Path
    html_path: Path
    tex_path: Path
    pdf_path: Path | None

