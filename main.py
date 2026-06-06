from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from briefing.config import load_settings
from briefing.workflow.daily import DailyBriefingWorkflow


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a daily Briefing issue.")
    parser.add_argument("--date", help="Issue date in YYYY-MM-DD format.")
    parser.add_argument("--send", action="store_true", help="Send the email after rendering.")
    parser.add_argument("--root", default=".", help="Project root directory.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    root = Path(args.root).resolve()
    settings = load_settings(root / "settings.toml", root=root)
    issue_date = date.fromisoformat(args.date) if args.date else date.today()

    workflow = DailyBriefingWorkflow(settings)
    result = workflow.run(issue_date=issue_date, send_mail=args.send)

    print(f"Briefing generated for {result.issue.date.isoformat()}")
    print(f"Archive: {result.archive_dir}")
    print(f"HTML: {result.html_path}")
    print(f"PDF: {result.pdf_path if result.pdf_path else 'not generated'}")


if __name__ == "__main__":
    main()

