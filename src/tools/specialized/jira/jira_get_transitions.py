# tools/specialized/jira/jira_get_transitions.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetTransitionsTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения доступных переходов статусов"""
        self.client = jira_client

    def execute(self, issue_id: str) -> dict:
        """Возвращает список переходов (например, 'To Do → In Progress') и их параметры"""
        pass