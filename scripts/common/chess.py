import io
import chess.pgn
from uuid import UUID, NAMESPACE_URL, uuid5

class Chess:

    @staticmethod
    def to_chess(pgn: str) -> chess.pgn.Game | None:
        return chess.pgn.read_game(io.StringIO(pgn))

    @staticmethod
    def game_id(game: chess.pgn.Game) -> UUID:
        return uuid5(NAMESPACE_URL, game.headers["Link"])
