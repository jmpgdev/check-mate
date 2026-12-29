from common.utils import Utils
from platforms.base import ChessClient
from common.chess import Chess
import logging
import io

logger = logging.getLogger(__name__)

class ChessComClient(ChessClient):

    def download(self, player_name: str) -> dict[str, str]:
        return self.archive(player_name)


    def archive(self, player_name: str) -> dict[str, str]:
        games = {}
        url = f"https://api.chess.com/pub/player/{player_name}/games/archives";
        data = Utils.get_json(url)

        if data:
            archives = data["archives"]
            logger.info("Archives downloaded successfully")
            logger.debug("Processing %d monthly archives...", len(archives))

            # TODO - Process All Archives
            json = Utils.get_json(archives[0])

            if json:
                for item in json["games"]:
                    game = Chess.to_chess(item["pgn"])
                    if game: # Avoid None
                        id = Chess.game_id(game)
                        games[id] = item["pgn"]

        return games
