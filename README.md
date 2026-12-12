# UEFN Dream

UEFN Dream is a replayable 2-4 player objective game built for Unreal Editor for Fortnite.

## Game Loop

1. Players join before the lobby timer expires.
2. Each of three rounds lasts 180 seconds.
3. Players collect Dream Shards and complete objectives.
4. The player with the highest score after round three wins.
5. Ties are resolved by remaining shards, then shortest elimination time.

## Repository Layout

- `docs/PLAN.md` - implementation roadmap and milestones
- `docs/GAME_RULES.md` - authoritative player-facing rules
- `data/dream_rules.json` - machine-readable rules configuration
- `src/dream_rules.py` - testable rules engine
- `tests/test_dream_rules.py` - regression suite
- `verse/DreamGame.verse` - UEFN/Verse integration template

## Run Regression Tests

```bash
python3 -m unittest discover -s tests -v
```

## Validate Rules

```bash
python3 scripts/validate_rules.py
```
