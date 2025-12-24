# tools/specialized/jira/jira_search_fields.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraSearchFieldsTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для поиска кастомных полей"""
        self.client = jira_client

    def execute(self, query: str) -> dict:
        """Ищет кастомные поля по названию и возвращает их конфигурацию"""
        pass