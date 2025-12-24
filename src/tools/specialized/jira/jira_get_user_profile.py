# tools/specialized/jira/jira_get_user_profile.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetUserProfileTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения профиля пользователя"""
        self.client = jira_client

    def execute(self, username: str) -> dict:
        """Возвращает имя, email, роль и активность пользователя"""
        pass

    def get_name(self) -> str:
        return "jira_get_user_profile"  # Имя, под которым инструмент зарегистрирован в ToolRouter

    def get_description(self) -> str:
        return (
            "Ищет задачи в Jira по JQL-запросу. "
        )