import os
from pathlib import Path
from domain.enums import ChessPlatform
from common.utils import Utils
from common.logger import Logger
from platforms.chess_com_client import ChessComClient
from platforms.base import ChessClient

import argparse

import logging

logger = logging.getLogger(__name__)

CLIENTS: dict[ChessPlatform, type[ChessClient]] = {
    ChessPlatform.ChessCom: ChessComClient,
}

# Download Class
class Download:

    def select_client(self, platform: ChessPlatform) -> ChessClient:
        if platform not in CLIENTS:
            raise ValueError(f"Plataforma no soportada: {platform}")
        return CLIENTS[platform]()

    def exec(self, player_name, platform, path):
        logger.debug("Verifying Path...")
        player_path = Path(os.path.join(path, player_name))
        player_path.mkdir(parents=True, exist_ok=True)

        client = self.select_client(platform);
        games = client.download(player_name)
        logger.info(f"{len(games)} games downloaded to [{player_path}]")

        for uuid, pgn in games.items():
            file_path = player_path / f"{uuid}.pgn"
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(pgn)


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
