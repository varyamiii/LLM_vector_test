# tools/specialized/jira/jira_search.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraSearchTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для поиска задач через JQL-запросы"""
        self.client = jira_client

    def execute(self, jql: str) -> dict:
        """Выполняет поиск задач и возвращает их ключи и основные поля"""
        issues = self.client.search_issues(jql)
        return {
            "status": "success",
            "data": [
                {"key": issue.key, "summary": issue.fields.summary}
                for issue in issues
            ],
            "metadata": {"issue_count": len(issues)}
        }

    def get_name(self) -> str:
        return "jira_search"  # Имя, под которым инструмент зарегистрирован в ToolRouter

    def get_description(self) -> str:
        return (
            "Ищет задачи в Jira по JQL-запросу. "
            "Пример запроса: 'project = MYPROJ AND status = Open'. "
            "Возвращает ключи задач и их заголовки."
        )