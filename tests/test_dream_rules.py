import unittest

from src.dream_rules import DreamRules, DreamRulesError


class DreamRulesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.rules = DreamRules()

    def test_supported_player_counts(self) -> None:
        self.assertTrue(self.rules.validate_player_count(2))
        self.assertTrue(self.rules.validate_player_count(4))
        self.assertFalse(self.rules.validate_player_count(1))
        self.assertFalse(self.rules.validate_player_count(5))

    def test_shard_awards_exact_score_and_dream_shard_count(self) -> None:
        player = {"id": "p1", "score": 0, "dreamShards": 0}
        self.rules.collect_shard(player)
        self.assertEqual(player["score"], 100)
        self.assertEqual(player["dreamShards"], 1)

    def test_duplicate_shard_id_is_rejected(self) -> None:
        player = {"id": "p1", "score": 0, "dreamShards": 0}
        self.rules.collect_shard(player, "shard-1")
        with self.assertRaises(DreamRulesError):
            self.rules.collect_shard(player, "shard-1")
        self.assertEqual(player["score"], 100)
        self.assertEqual(player["dreamShards"], 1)

    def test_objective_completion_only_scores_once(self) -> None:
        player = {"id": "p1", "score": 0}
        self.rules.complete_objective(player)
        self.rules.complete_objective(player)
        self.assertEqual(player["score"], 500)

    def test_survival_bonus_only_scores_once(self) -> None:
        player = {"id": "p1", "score": 0}
        self.rules.survive_round(player)
        self.rules.survive_round(player)
        self.assertEqual(player["score"], 50)

    def test_higher_score_wins(self) -> None:
        players = [
            {"id": "p1", "score": 700, "dreamShards": 2},
            {"id": "p2", "score": 800, "dreamShards": 1},
        ]
        self.assertEqual(self.rules.winner(players), "p2")

    def test_shard_count_breaks_score_tie(self) -> None:
        players = [
            {"id": "p1", "score": 800, "dreamShards": 2},
            {"id": "p2", "score": 800, "dreamShards": 3},
        ]
        self.assertEqual(self.rules.winner(players), "p2")

    def test_last_elimination_breaks_remaining_tie(self) -> None:
        players = [
            {"id": "p1", "score": 800, "dreamShards": 3, "lastEliminated": 20},
            {"id": "p2", "score": 800, "dreamShards": 3, "lastEliminated": 40},
        ]
        self.assertEqual(self.rules.winner(players), "p2")

    def test_complete_tie_is_a_draw(self) -> None:
        players = [
            {"id": "p1", "score": 800, "dreamShards": 3, "lastEliminated": 40},
            {"id": "p2", "score": 800, "dreamShards": 3, "lastEliminated": 40},
        ]
        self.assertIsNone(self.rules.winner(players))

    def test_empty_match_has_no_winner(self) -> None:
        self.assertIsNone(self.rules.winner([]))

    def test_invalid_round_seconds_are_rejected(self) -> None:
        invalid = {
            "minPlayers": 2,
            "maxPlayers": 4,
            "roundCount": 3,
            "roundSeconds": 0,
            "points": {"dreamShard": 100, "objective": 500, "survival": 50},
        }
        with self.assertRaises(DreamRulesError):
            DreamRules(invalid)


if __name__ == "__main__":
    unittest.main()
