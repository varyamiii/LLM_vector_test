# tools/specialized/jira/jira_get_project_issues.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetProjectIssuesTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения задач проекта"""
        self.client = jira_client

    def execute(self, project_key: str) -> dict:
        """Возвращает список задач проекта с их статусами и приоритетами"""
        pass