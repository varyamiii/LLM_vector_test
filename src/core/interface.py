# core/interface.py
from abc import ABC, abstractmethod
from typing import Dict, Any

class Tool(ABC):
    """
    Абстрактный интерфейс для всех инструментов системы.
    Любой инструмент (Jira, кэш, векторный поиск) должен наследоваться от этого класса.
    """
    
    @abstractmethod
    def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Выполняет логику инструмента и возвращает результат.
        
        :param kwargs: Параметры, переданные из LLM (например, {"jql": "project = PROJ"})
        :return: Словарь с результатом выполнения (может содержать данные, ошибки, метаданные)
        
        Пример возвращаемого значения:
        {
            "status": "success",
            "data": { ... },  # Полезные данные
            "metadata": { ... }  # Дополнительная информация (источники, время выполнения)
        }
        """
        pass

    def get_name(self) -> str:
        """
        Возвращает имя инструмента (должно совпадать с именем, под которым он зарегистрирован в ToolRouter).
        По умолчанию — имя класса в нижнем регистре.
        """
        return self.__class__.__name__.lower()

    def get_description(self) -> str:
        """
        Возвращает краткое описание инструмента для LLM.
        Должно быть написано так, чтобы LLM понимало, когда использовать этот инструмент.
        """
        return "No description provided"