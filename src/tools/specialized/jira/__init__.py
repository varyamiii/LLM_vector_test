# tools/specialized/jira/__init__.py
from tools import tool_router
from .jira_client import JiraClient
from .jira_search import JiraSearchTool
from .jira_get_issue import JiraGetIssueTool
#и тд, мне лень писать

jira_client = JiraClient(
    server="https://jira.mts",
    token="YOUR_API_TOKEN"
)

tool_router.register_tool("jira_search", JiraSearchTool(jira_client))
tool_router.register_tool("jira_get_issue", JiraGetIssueTool(jira_client))
# и тд, мне лень писать - регистрация всех инструментов