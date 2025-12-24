# tools/specialized/jira/jira_get_issue.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetIssueTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения деталей задачи по ID"""
        self.client = jira_client

    def execute(self, issue_id: str) -> dict:
        """Возвращает заголовок, статус, описание и другие поля задачи"""
        pass