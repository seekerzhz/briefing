from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from briefing.config import Settings


class PDFCompiler:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def compile(self, tex_path: Path) -> Path | None:
        if not self.settings.pdf.enabled:
            return None
        engine = shutil.which(self.settings.pdf.engine)
        if not engine:
            return None

        subprocess.run(
            [engine, "-interaction=nonstopmode", tex_path.name],
            cwd=tex_path.parent,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        pdf_path = tex_path.with_suffix(".pdf")
        return pdf_path if pdf_path.exists() else None

