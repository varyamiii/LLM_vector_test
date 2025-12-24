# tools/specialized/jira/jira_get_sprint_issues.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetSprintIssuesTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения задач спринта"""
        self.client = jira_client

    def execute(self, sprint_id: int) -> dict:
        """Возвращает задачи спринта с их статусами и оценками"""
        pass