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
    
    def get_name(self) -> str:
        return "jira_search_fields"  # Имя, под которым инструмент зарегистрирован в ToolRouter

    def get_description(self) -> str:
        return (
            "Ищет задачи в Jira по JQL-запросу. "
        )