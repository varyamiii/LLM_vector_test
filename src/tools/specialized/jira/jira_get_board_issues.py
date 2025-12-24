# tools/specialized/jira/jira_get_board_issues.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetBoardIssuesTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения задач доски"""
        self.client = jira_client

    def execute(self, board_id: int) -> dict:
        """Возвращает задачи доски с их статусами и позициями на борде"""
        pass