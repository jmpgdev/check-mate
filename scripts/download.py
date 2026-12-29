from pathlib import Path

import requests
import logging
import argparse

logger = logging.getLogger(__name__)

from enum import StrEnum

class ChessPlatform(StrEnum):
    ChessCom = "chess.com"
    Lichess = "lichess"

class Download:

    def get_json(self, url):
        response = requests.get(url, headers={"User-Agent": "Tool"})

        if response.status_code == 200:
            return response.json()

        print(f"Could not download [{url}], code {response.status_code}")
        return None


    def exec(self, player_name, plattform, path):
        logger.debug('Downloading archives...')
        print("Downloading archives...")

        match plattform:
            case ChessPlatform.ChessCom:
                url = f"https://api.chess.com/pub/player/{player_name}/games/archives";
            case ChessPlatform.Lichess:
                url = f"https://api.chess.com/pub/player/{player_name}/games/archives";
            case _:
                logger.error('Invalid Plattform')
                return

        json = self.get_json(url)

        if json:
            logger.debug("Archives downloaded successfully")
            logger.debug("Downloading games...")

            urls = json["archives"]
            games = []

            for url in urls:
                json = self.get_json(url)

                if json:
                    games.extend(json["games"])

            pgns = [game["pgn"] for game in games if "pgn" in game]

            path.mkdir(parents=True, exist_ok=True)
            file_path = path / f"{player_name}.pgn"

            with open(file_path, "w", encoding="utf-8") as f:
                f.write("\n\n".join(pgns))

            logger.info(f"{len(pgns)} games downloaded to [{file_path}]")


# Default Download Path (Relative)
DOWNLOAD_PATH = Path(__file__).resolve().parent.parent / "downloads"

if __name__ == "__main__":
    # Logging Configuration
    logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
    # Argument Parser
    parser = argparse.ArgumentParser(description="Descarga las partidas de un jugador de Chess.com")
    parser.add_argument("player", help="Usuario")
    # Optional Parameters
    parser.add_argument("--platform", type=ChessPlatform, choices=list(ChessPlatform), default=ChessPlatform.ChessCom, help="Chess Plataforma")
    parser.add_argument("--path", type=Path, default=DOWNLOAD_PATH, help="Carpeta de descarga")
    args = parser.parse_args()
    # Execute Download Process
    Download().exec(args.player, args.platform, args.path)
