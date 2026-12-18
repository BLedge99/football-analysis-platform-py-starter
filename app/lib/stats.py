from __future__ import annotations
 
from dataclasses import dataclass
from typing import Iterable
 
from app.store.football_store import SeasonMatch, StandingRow


@dataclass(frozen=True)
class StatsRow:
    team_id: int
    team_name: str
    team_tla: str 
    crest: str
    position: int
    match_count: int
    avg_gf: float
    avg_gc: float
    clean_sheeets: int
    wins: int
    draws: int
    losses: int


def average(total: int, count: int) -> float:
    return total / count if count else 0.0


def calculate_clean_sheets(matches:Iterable[SeasonMatch]) -> dict[int,int]:
    count: dict[int,int] = {}
    for match in matches: 
        if match.away_score == 0:
            count[match.home_team_id] = count.get(match.home_team_id, 0) + 1
        if match.home_score == 0:
            count[match.away_team_id] = count.get(match.away_team_id, 0) + 1
    return count


def calculate_stats(standings: Iterable[StandingRow], matches: Iterable[SeasonMatch]) -> list[StatsRow]:
    clean_sheets = calculate_clean_sheets(matches)
    sorted_standings = sorted(standings, key=lambda row: row.position)
    team_stats = []

    for row in sorted_standings:
        stats = StatsRow(
            team_id=row.team_id,
            team_name=row.team_name,
            team_tla=row.team_tla,
            crest=row.crest,
            position=row.position,
            matches_played=row.played_games,
            average_goals_scored=average(row.goals_for, row.played_games),
            average_goals_conceded=average(row.goals_against, row.played_games),
            clean_sheets=clean_sheets.get(row.team_id, 0),
            wins=row.won,
            draws=row.draw,
            losses=row.lost,
        )

        team_stats.append(stats)

    return team_stats



