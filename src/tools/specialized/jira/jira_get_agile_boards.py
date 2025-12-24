# tools/specialized/jira/jira_get_agile_boards.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetAgileBoardsTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения Agile-досок"""
        self.client = jira_client

    def execute(self) -> dict:
        """Возвращает список досок (Scrum/Kanban) с их ID и типами"""
        pass