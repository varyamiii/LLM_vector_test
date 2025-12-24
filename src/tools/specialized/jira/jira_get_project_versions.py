# tools/specialized/jira/jira_get_project_versions.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetProjectVersionsTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения версий проекта"""
        self.client = jira_client

    def execute(self, project_key: str) -> dict:
        """Возвращает список версий проекта (релизов) с датами и статусами"""
        pass