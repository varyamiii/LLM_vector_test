# tools/specialized/jira/jira_batch_get_changelogs.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraBatchGetChangelogsTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для массового получения истории изменений"""
        self.client = jira_client

    def execute(self, issue_ids: list) -> dict:
        """Возвращает историю изменений для нескольких задач за один запрос"""
        pass

    def get_name(self) -> str:
        return "jira_batch_get_changelogs"  # Имя, под которым инструмент зарегистрирован в ToolRouter

    def get_description(self) -> str:
        return (
            "Ищет задачи в Jira по JQL-запросу. "
        )