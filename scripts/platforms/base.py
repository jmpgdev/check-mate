from abc import ABC, abstractmethod

class ChessClient(ABC):
    @abstractmethod
    def download(self, player_name: str) -> dict[str, str]:
        """Devuelve un PGN por partida."""
