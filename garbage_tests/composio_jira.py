from composio import Composio
from composio.tools import ToolFactory

# Инициализация Composio
composio = Composio(api_key="ваш_api_ключ")

# Получение Jira инструмента
jira = ToolFactory.get_tool("jira")

# Пример: Создание задачи в Jira
def create_jira_issue(project_key, summary, description, issue_type="Task"):
    """Создает новую задачу в Jira"""
    response = jira.create_issue(
        projectKey=project_key,
        summary=summary,
        description=description,
        issueType=issue_type
    )
    return response

# Пример: Получение задачи по ID
def get_jira_issue(issue_id):
    """Получает информацию о задаче по ее ID"""
    return jira.get_issue(issue_id=issue_id)

# Пример использования
if __name__ == "__main__":
    # Создание задачи
    new_issue = create_jira_issue(
        project_key="PROJ",
        summary="Новая задача из Composio",
        description="Это задача, созданная через Composio API"
    )
    print(f"Создана задача: {new_issue.get('key', 'N/A')}")
    
    # Получение задачи
    issue_details = get_jira_issue(issue_id="PROJ-123")
    print(f"Детали задачи: {issue_details}")