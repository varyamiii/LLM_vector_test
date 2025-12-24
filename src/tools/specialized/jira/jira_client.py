# tools/specialized/jira/jira_client.py
from typing import List, Dict, Any

class JiraClient:
    def __init__(self, server: str, token: str):
        """Инициализация клиента для подключения к Jira API"""
        pass

    def search_issues(self, jql: str) -> List[Any]:
        """Выполняет поиск задач по JQL-запросу (например, 'project = PROJ AND status = Open')"""
        pass

    def get_issue(self, issue_id: str) -> Any:
        """Получает полные данные задачи по её ID (например, 'PROJ-123')"""
        pass

    def get_all_projects(self) -> List[Any]:
        """Возвращает список всех проектов в Jira"""
        pass

    def get_project_issues(self, project_key: str) -> List[Any]:
        """Получает все задачи проекта по его ключу (например, 'PROJ')"""
        pass

    def get_worklog(self, issue_id: str) -> List[Any]:
        """Возвращает историю трудозатрат по задаче"""
        pass

    def get_transitions(self, issue_id: str) -> List[Any]:
        """Получает доступные переходы статусов для задачи"""
        pass

    def search_fields(self, query: str) -> List[Any]:
        """Ищет кастомные поля по названию/описанию"""
        pass

    def get_agile_boards(self) -> List[Any]:
        """Возвращает список всех Agile-досок (Scrum/Kanban)"""
        pass

    def get_board_issues(self, board_id: int) -> List[Any]:
        """Получает задачи доски по её ID"""
        pass

    def get_sprints_from_board(self, board_id: int) -> List[Any]:
        """Возвращает список спринтов для доски"""
        pass

    def get_sprint_issues(self, sprint_id: int) -> List[Any]:
        """Получает задачи спринта по его ID"""
        pass

    def get_issue_link_types(self) -> List[Any]:
        """Возвращает типы связей между задачами (например, 'Blocks', 'Relates to')"""
        pass

    def batch_get_changelogs(self, issue_ids: List[str]) -> Dict[str, Any]:
        """Получает историю изменений для нескольких задач за один запрос"""
        pass

    def get_user_profile(self, username: str) -> Any:
        """Возвращает профиль пользователя по логину"""
        pass

    def download_attachments(self, issue_id: str) -> List[Dict]:
        """Скачивает вложения задачи (возвращает метаданные файлов)"""
        pass

    def get_project_versions(self, project_key: str) -> List[Any]:
        """Возвращает список версий проекта (релизов)"""
        pass