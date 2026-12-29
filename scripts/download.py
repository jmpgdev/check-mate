import os
from pathlib import Path
from common.enums import ChessPlatform
from common.utils import Utils
from common.logger import Logger

import requests
import argparse

import logging

logger = logging.getLogger(__name__)

CLIENTS: dict[ChessPlatform, type[ChessClient]] = {
    ChessPlatform.ChessCom: ChessComClient,
}

# Download Class
class Download:

    def create_client(platform: ChessPlatform) -> ChessClient:
        if platform not in CLIENTS:
            raise ValueError(f"Plataforma no soportada: {platform}")
        return CLIENTS[platform]()

    def exec(self, player_name, plattform, path):
        logger.debug("Verifying Path...")
        player_path = Path(os.path.join(path, player_name))
        player_path.mkdir(parents=True, exist_ok=True)

        logger.debug('Checking Plattform...')
        match plattform:
            case ChessPlatform.ChessCom:
                url = f"https://api.chess.com/pub/player/{player_name}/games/archives";
            case ChessPlatform.Lichess:
                url = f"https://api.chess.com/pub/player/{player_name}/games/archives";
            case _:
                logger.error('Invalid Plattform')
                return

        logger.debug("Downloading Files...")



            # pgns = [game["pgn"] for game in games if "pgn" in game]

            for game in games:
                if "pgn" in game:
                    uuid = game["uuid"]
                    file_path = player_path / f"{uuid}.pgn"
                    pgn = game["pgn"]
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(pgn)

            logger.info(f"{len(games)} games downloaded to [{player_path}]")


# Default Download Path (Relative)
DOWNLOAD_PATH = Path(__file__).resolve().parent.parent / "downloads"

if __name__ == "__main__":
    Logger.setup()
    # Argument Parser
    parser = argparse.ArgumentParser(description="Descarga las partidas de un jugador de Chess.com")
    parser.add_argument("player", help="Usuario")
    # Optional Parameters
    parser.add_argument("--platform", type=ChessPlatform, choices=list(ChessPlatform), default=ChessPlatform.ChessCom, help="Chess Plataforma")
    parser.add_argument("--path", type=Path, default=DOWNLOAD_PATH, help="Carpeta de descarga")
    args = parser.parse_args()
    # Execute Download Process
    Download().exec(args.player, args.platform, args.path)
