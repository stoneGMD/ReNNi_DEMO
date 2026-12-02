import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))

from scripts import game_play


if __name__ == "__main__":
    game_play.game_run()