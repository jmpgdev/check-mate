from abc import ABC, abstractmethod

class ChessClient(ABC):
    @abstractmethod
    def download(self, player_name: str) -> list[str]:
        """Devuelve un PGN por partida."""
