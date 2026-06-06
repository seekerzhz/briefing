from __future__ import annotations

from datetime import date

from briefing.workflow.daily import DailyBriefingWorkflow


class DailyScheduler:
    def __init__(self, workflow: DailyBriefingWorkflow) -> None:
        self.workflow = workflow

    def run_today(self, send_mail: bool = False):
        return self.workflow.run(date.today(), send_mail=send_mail)

