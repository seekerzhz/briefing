from __future__ import annotations

from datetime import date

from briefing.models import Topic


class TopicPlanner:
    """Controls editorial scope so the LLM does not freely pick topics."""

    WEEKLY_PLAN = {
        0: ("社会科学", "The quiet value of public benches", "城市公共空间如何影响陌生人之间的信任"),
        1: ("科技", "When a small tool changes a classroom", "技术进入课堂时应服务注意力而非取代思考"),
        2: ("商业经济", "The shop that learned to wait", "耐心、库存与小生意的现金流"),
        3: ("法律教育", "A rule written for the playground", "规则如何帮助学生理解公平与责任"),
        4: ("历史文化", "A letter kept in a museum drawer", "普通人的记录如何成为历史的一部分"),
        5: ("综合", "The morning train and the lost notebook", "日常事件中的选择、善意与秩序"),
        6: ("复盘", "What the week taught us about attention", "回顾一周议题，提炼阅读中的共同线索"),
    }

    def plan(self, issue_date: date) -> Topic:
        category, title, angle = self.WEEKLY_PLAN[issue_date.weekday()]
        return Topic(category=category, title=title, angle=angle)

