from __future__ import annotations

import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv

from briefing.config import Settings
from briefing.models import Issue


class MailSender:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        load_dotenv(settings.root / ".env")

    def send(self, issue: Issue, html: str, pdf_path: Path | None) -> bool:
        if not self.settings.mail.enabled or not self.settings.mail.subscribers:
            return False

        host = os.getenv("SMTP_HOST")
        port = int(os.getenv("SMTP_PORT", "587"))
        username = os.getenv("SMTP_USERNAME")
        password = os.getenv("SMTP_PASSWORD")
        if not host or not username or not password:
            raise RuntimeError("SMTP is enabled but SMTP_HOST, SMTP_USERNAME, or SMTP_PASSWORD is missing.")

        message = EmailMessage()
        message["Subject"] = f"Briefing · {issue.topic.title}"
        message["From"] = self.settings.mail.from_email
        message["To"] = ", ".join(self.settings.mail.subscribers)
        message.set_content("Your Briefing issue is attached. Please view this email in an HTML client.")
        message.add_alternative(html, subtype="html")

        if pdf_path and pdf_path.exists():
            message.add_attachment(
                pdf_path.read_bytes(),
                maintype="application",
                subtype="pdf",
                filename=pdf_path.name,
            )

        with smtplib.SMTP(host, port) as smtp:
            smtp.starttls()
            smtp.login(username, password)
            smtp.send_message(message)
        return True

