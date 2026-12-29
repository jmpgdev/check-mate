from common.utils import Utils
from plattforms.base import ChessClient
import logging

logger = logging.getLogger(__name__)

class ChessComClient(ChessClient):

    def download(self, player_name: str) -> list[str]:
        return self.archive(player_name)


    def archive(self, player_name: str) -> list[str]:
        url = f"https://api.chess.com/pub/player/{player_name}/games/archives";
        json = Utils.get_json(url)

        if json:
            logger.info("Archives downloaded successfully")

            logger.debug("Processing games...")
            print(json)

            urls = json["archives"]
            games = []

            #TODO - Process All Archives
            #for url in urls:
            json = Utils.get_json(urls[0])

            if json:
                games.extend(json["games"])
                return games

        return []
