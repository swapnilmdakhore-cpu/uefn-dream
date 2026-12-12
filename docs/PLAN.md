# UEFN Dream - Project Plan

## Product Goal

Create a short, readable objective-based UEFN match where a player wins by
making stronger decisions than other players across three rounds.

## Assumptions

- 2-4 local or connected players.
- One server-authoritative match.
- No mandatory elimination mechanic.
- Three rounds, each lasting 180 seconds.
- The winning player is selected using deterministic tie-break rules.

## Milestones

### M1 - Rules Foundation

- [ ] Publish machine-readable match rules.
- [ ] Implement match, round, score, and tie-break validation.
- [ ] Add regression tests for invalid and boundary cases.

### M2 - UEFN Integration

- [ ] Add lobby and match state handling.
- [ ] Connect shard pickups and objective devices.
- [ ] Display score and remaining round time.
- [ ] Persist the match winner until reset.

### M3 - Multiplayer Reliability

- [ ] Validate all score changes on the server.
- [ ] Reject stale or repeated round events.
- [ ] Test player disconnect and reconnect behavior.
- [ ] Test uneven player counts and zero-player matches.

### M4 - Playtest and Release

- [ ] Run a 2-player, 3-player, and 4-player playtest.
- [ ] Verify every rule against observed match behavior.
- [ ] Package island metadata and setup instructions.

## Acceptance Criteria

- A match never starts with fewer than 2 or more than 4 players.
- A round can end only at timeout or by the configured completion condition.
- Duplicate shard events do not award duplicate points.
- A tied match uses the documented tie-break order.
- The rules configuration and implementation use the same constants.
