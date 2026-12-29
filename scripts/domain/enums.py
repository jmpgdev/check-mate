from enum import StrEnum

class ChessPlatform(StrEnum):
    ChessCom = "chess.com"
    Lichess = "lichess"

from enum import StrEnum

class TimeClass(StrEnum):
    BULLET = "bullet"
    BLITZ = "blitz"
    RAPID = "rapid"
    DAILY = "daily"
