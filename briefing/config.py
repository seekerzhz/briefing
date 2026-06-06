from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class PathSettings:
    prompts: Path
    examples: Path
    templates: Path
    branding: Path
    archive: Path
    workspace: Path


@dataclass(frozen=True)
class ContentSettings:
    level: str
    min_words: int
    max_words: int
    style: str


@dataclass(frozen=True)
class LlmSettings:
    provider: str
    model: str


@dataclass(frozen=True)
class PdfSettings:
    engine: str
    enabled: bool


@dataclass(frozen=True)
class MailSettings:
    provider: str
    enabled: bool
    from_email: str
    subscribers: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class AppSettings:
    name: str
    timezone: str
    base_url: str


@dataclass(frozen=True)
class Settings:
    root: Path
    app: AppSettings
    content: ContentSettings
    paths: PathSettings
    llm: LlmSettings
    pdf: PdfSettings
    mail: MailSettings


def _path(root: Path, value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else root / path


def load_settings(path: Path, root: Path | None = None) -> Settings:
    root = (root or path.parent).resolve()
    data: dict[str, Any] = tomllib.loads(path.read_text(encoding="utf-8"))

    app = data.get("app", {})
    content = data.get("content", {})
    paths = data.get("paths", {})
    llm = data.get("llm", {})
    pdf = data.get("pdf", {})
    mail = data.get("mail", {})

    return Settings(
        root=root,
        app=AppSettings(
            name=app.get("name", "Briefing"),
            timezone=app.get("timezone", "Asia/Shanghai"),
            base_url=app.get("base_url", "http://localhost:5173"),
        ),
        content=ContentSettings(
            level=content.get("level", "stable-intermediate"),
            min_words=int(content.get("min_words", 150)),
            max_words=int(content.get("max_words", 250)),
            style=content.get("style", "New Concept English"),
        ),
        paths=PathSettings(
            prompts=_path(root, paths.get("prompts", "prompts")),
            examples=_path(root, paths.get("examples", "examples")),
            templates=_path(root, paths.get("templates", "templates")),
            branding=_path(root, paths.get("branding", "branding")),
            archive=_path(root, paths.get("archive", "archive")),
            workspace=_path(root, paths.get("workspace", "workspace")),
        ),
        llm=LlmSettings(
            provider=llm.get("provider", "mock"),
            model=llm.get("model", "gpt-5"),
        ),
        pdf=PdfSettings(
            engine=pdf.get("engine", "xelatex"),
            enabled=bool(pdf.get("enabled", True)),
        ),
        mail=MailSettings(
            provider=mail.get("provider", "smtp"),
            enabled=bool(mail.get("enabled", False)),
            from_email=mail.get("from_email", "Briefing <briefing@example.com>"),
            subscribers=list(mail.get("subscribers", [])),
        ),
    )

