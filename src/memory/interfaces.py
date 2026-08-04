from abc import ABC, abstractmethod
from typing import Any, List, Dict, Optional

class IRecallStorage(ABC):
    """
    Interface defining generic insert, retrieve, update, and delete operations.
    This abstraction ensures core logic is agnostic to the underlying database technology.
    """
    @abstractmethod
    def add_memory(self, content: str, metadata: dict = None) -> str:
        pass

    @abstractmethod
    def get_memory(self, memory_id: str) -> Optional[dict]:
        pass

    @abstractmethod
    def search_memory(self, query: str, n_results: int = 5) -> List[dict]:
        pass

    @abstractmethod
    def delete_memory(self, memory_id: str) -> bool:
        pass

    @abstractmethod
    def list_memories(self, include_metadata: bool = False) -> List[dict]:
        pass

class NLTranslator(ABC):
    """
    Service responsible for mapping raw storage schemas (like graph edges or vector metadata)
    into human/LLM-readable text.
    """
    @abstractmethod
    def translate_to_nl(self, data: Any) -> str:
        pass
