import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.dream_rules import DreamRules


def main() -> None:
    rules = DreamRules()
    print(
        "Rules valid: "
        f"{rules.rules['minPlayers']}-{rules.rules['maxPlayers']} players, "
        f"{rules.rules['roundCount']} rounds"
    )


if __name__ == "__main__":
    main()
