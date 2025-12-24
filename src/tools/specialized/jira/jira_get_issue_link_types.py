# tools/specialized/jira/jira_get_issue_link_types.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetIssueLinkTypesTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения типов связей задач"""
        self.client = jira_client

    def execute(self) -> dict:
        """Возвращает список типов связей (например, 'Blocks', 'Relates to')"""
        pass