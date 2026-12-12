# UEFN Dream integration template.
#
# This file documents the server-authoritative device contract used by the rules
# engine. Device names and Verse APIs must be matched to the UEFN project API
# available in the target Fortnite release.

DreamRoundStatus := enum:
    Waiting
    Active
    Complete

DreamMatchState := class:
    var RoundStatus:DreamRoundStatus = DreamRoundStatus.Waiting
    var CurrentRound:int = 0
    var MatchComplete<public>:logic = false

# Recommended UEFN device contract:
# - Round timer: event when time expires
# - Shard collectible: event with collecting player
# - Objective: event with completing player
# - Scoreboard: set player score
# - Eliminator: event with eliminated player and elimination timestamp
#
# Server-only Verse logic should:
# 1. Validate player count at match start.
# 2. Ignore events while no round is active.
# 3. Consume shard and objective events exactly once.
# 4. Award only configured point values.
# 5. Choose the winner using score, shard count, then elimination order.
