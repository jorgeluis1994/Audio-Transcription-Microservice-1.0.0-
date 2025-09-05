# application/ports/audio_repository_port.py

from abc import ABC, abstractmethod
from typing import Any

class AudioRepositoryPort(ABC):
    @abstractmethod
    async def save(self, audio_data: Any) -> str:
        pass
