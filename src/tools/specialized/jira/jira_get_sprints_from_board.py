# tools/specialized/jira/jira_get_sprints_from_board.py
from core.interface import Tool
from .jira_client import JiraClient

class JiraGetSprintsFromBoardTool(Tool):
    def __init__(self, jira_client: JiraClient):
        """Инструмент для получения спринтов доски"""
        self.client = jira_client

    def execute(self, board_id: int) -> dict:
        """Возвращает список спринтов (активных, будущих, завершенных)"""
        pass