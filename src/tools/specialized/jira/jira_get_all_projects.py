# tools/specialized/jira/jira_get_all_projects.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetAllProjectsTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения списка всех проектов"""
        self.client = jira_client

    def execute(self) -> dict:
        """Возвращает ключи, названия и типы всех проектов в Jira"""
        pass