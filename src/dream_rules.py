import json
from pathlib import Path
from typing import Dict, Iterable, Optional


REPO_ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = REPO_ROOT / "data" / "dream_rules.json"


class DreamRulesError(ValueError):
    pass


class DreamRules:
    def __init__(self, rules: Optional[Dict] = None) -> None:
        self.rules = rules or json.loads(RULES_PATH.read_text(encoding="utf-8"))
        self.validate()

    def validate(self) -> None:
        required = ("minPlayers", "maxPlayers", "roundCount", "roundSeconds", "points")
        missing = [key for key in required if key not in self.rules]
        if missing:
            raise DreamRulesError(f"Missing required rules: {', '.join(missing)}")

        if self.rules["minPlayers"] < 1:
            raise DreamRulesError("minPlayers must be at least 1")
        if self.rules["minPlayers"] > self.rules["maxPlayers"]:
            raise DreamRulesError("minPlayers cannot exceed maxPlayers")
        if self.rules["roundCount"] < 1:
            raise DreamRulesError("roundCount must be at least 1")
        if self.rules["roundSeconds"] < 1:
            raise DreamRulesError("roundSeconds must be at least 1")

        for name in ("dreamShard", "objective", "survival"):
            if name not in self.rules["points"]:
                raise DreamRulesError(f"Missing point rule: {name}")
            if self.rules["points"][name] < 0:
                raise DreamRulesError(f"{name} points cannot be negative")

    def validate_player_count(self, count: int) -> bool:
        return self.rules["minPlayers"] <= count <= self.rules["maxPlayers"]

    def collect_shard(self, player: Dict, shard_id: Optional[str] = None) -> Dict:
        collected_shards = set(player.get("collectedShardIds", []))
        if shard_id is not None:
            if shard_id in collected_shards:
                raise DreamRulesError("The same shard cannot award points twice")
            collected_shards.add(shard_id)
            player["collectedShardIds"] = sorted(collected_shards)
        player["dreamShards"] = player.get("dreamShards", 0) + 1
        player["score"] = player.get("score", 0) + self.rules["points"]["dreamShard"]
        return player

    def complete_objective(self, player: Dict) -> Dict:
        if player.get("objectiveCompleted"):
            return player
        player["objectiveCompleted"] = True
        player["score"] = player.get("score", 0) + self.rules["points"]["objective"]
        return player

    def survive_round(self, player: Dict) -> Dict:
        if player.get("survivedRound"):
            return player
        player["survivedRound"] = True
        player["score"] = player.get("score", 0) + self.rules["points"]["survival"]
        return player

    def winner(self, players: Iterable[Dict]) -> Optional[str]:
        candidates = list(players)
        if not candidates:
            return None

        highest_score = max(player.get("score", 0) for player in candidates)
        candidates = [player for player in candidates if player.get("score", 0) == highest_score]
        if len(candidates) == 1:
            return candidates[0]["id"]

        highest_shards = max(player.get("dreamShards", 0) for player in candidates)
        candidates = [
            player for player in candidates
            if player.get("dreamShards", 0) == highest_shards
        ]
        if len(candidates) == 1:
            return candidates[0]["id"]

        most_surviving = max(player.get("lastEliminated", -1) for player in candidates)
        candidates = [
            player for player in candidates
            if player.get("lastEliminated", -1) == most_surviving
        ]
        if len(candidates) == 1:
            return candidates[0]["id"]
        return None
