# tools/specialized/jira/jira_get_worklog.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetWorklogTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения истории трудозатрат"""
        self.client = jira_client

    def execute(self, issue_id: str) -> dict:
        """Возвращает список записей трудозатрат по задаче (автор, время, комментарий)"""
        pass