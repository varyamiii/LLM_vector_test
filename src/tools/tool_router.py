# tools/tool_router.py
from typing import Dict, List, Any
from core.interface import Tool  

class ToolRouter:
    """
    Центральный диспетчер для всех инструментов системы.
    Управляет регистрацией, поиском и вызовом инструментов.
    """
    
    def __init__(self):
        """Инициализирует пустой реестр инструментов"""
        self.tools: Dict[str, Tool] = {}
    
    def register_tool(self, name: str, tool: Tool):
        """
        Регистрирует инструмент в системе.
        
        :param name: Уникальное имя инструмента (должно совпадать с tool.get_name())
        :param tool: Экземпляр инструмента, наследующий Tool
        :raises ValueError: Если имя уже занято
        """
        if name in self.tools:
            raise ValueError(f"Инструмент с именем '{name}' уже зарегистрирован")
        self.tools[name] = tool
    
    def route(self, tool_call: Dict[str, Any]) -> Dict[str, Any]:
        """
        Маршрутизирует вызов к нужному инструменту.
        
        :param tool_call: Словарь с именем инструмента и аргументами
        :return: Результат выполнения инструмента
        :raises KeyError: Если инструмент не найден
        :raises TypeError: Если аргументы не соответствуют ожидаемым
        """
        tool_name = tool_call["name"]
        tool_args = tool_call.get("args", {})
        
        if tool_name not in self.tools:
            raise KeyError(f"Инструмент '{tool_name}' не найден")
        
        tool = self.tools[tool_name]
        return tool.execute(**tool_args)
    
    def get_available_tools(self) -> List[Dict[str, str]]:
        """
        Возвращает список доступных инструментов с их описаниями.
        Используется для генерации промптов для LLM.
        
        :return: Список словарей с ключами 'name' и 'description'
        """
        return [
            {"name": tool.get_name(), "description": tool.get_description()}
            for tool in self.tools.values()
        ]
    
    def get_tool_schema(self, tool_name: str) -> Dict[str, Any]:
        """
        Возвращает схему параметров инструмента (для валидации).
        Может быть реализовано через Pydantic-модели в будущем.
        
        :param tool_name: Имя инструмента
        :return: Описание ожидаемых параметров
        """
        # Пока заглушка — в реальной системе может использовать методы инструмента
        return {"parameters": "Описание параметров будет добавлено позже"}