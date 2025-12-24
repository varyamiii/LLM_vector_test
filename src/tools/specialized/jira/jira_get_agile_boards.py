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

    def get_name(self) -> str:
        return "jira_get_agile_boards"  # Имя, под которым инструмент зарегистрирован в ToolRouter

    def get_description(self) -> str:
        return (
            "Ищет задачи в Jira по JQL-запросу. "
        )