# tools/specialized/jira/jira_download_attachments.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraDownloadAttachmentsTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для скачивания вложений задачи"""
        self.client = jira_client

    def execute(self, issue_id: str) -> dict:
        """Возвращает метаданные вложений (имя, тип, ссылка для скачивания)"""
        pass

    def get_name(self) -> str:
        return "jira_download_attachments"  # Имя, под которым инструмент зарегистрирован в ToolRouter

    def get_description(self) -> str:
        return (
            "Ищет задачи в Jira по JQL-запросу. "
        )