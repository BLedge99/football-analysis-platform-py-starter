from __future__ import annotations
 
from dataclasses import dataclass
from typing import Iterable
 
from app.store.football_store import SeasonMatch, StandingRow


@dataclass(frozen=True)
class StatsRow:
    team_id: int
    team_name: str
    team_tla: str | None
    crest: str | None
    position: int
    match_count: int
    avg_gf: float
    avg_gc: float
    avg_h_gf: float
    avg_h_gc: float
    avg_a_gf: float
    avg_a_gc: float
    clean_sheets: int
    wins: int
    draws: int
    losses: int
    home_gd: int
    away_gd: int
    biggest_win: str
    biggest_loss: str


@dataclass
class MatchStatsRow:
    home_games: int = 0
    home_goals: int = 0
    home_conceeded: int = 0
    home_gd: int = 0
    away_games: int = 0
    away_goals: int = 0
    away_conceeded: int = 0
    away_gd: int = 0
    biggest_win: str = "-"
    biggest_win_by: int = -1
    biggest_loss: str = "-"
    biggest_loss_by: int =-1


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


def calculate_by_home_away(matches:Iterable[SeasonMatch]) -> dict[int, MatchStatsRow]:
    total: dict[int, MatchStatsRow] = {}
    for match in matches:
        margin = match.home_score - match.away_score

        home = total.setdefault(match.home_team_id, MatchStatsRow())
        away = total.setdefault(match.away_team_id, MatchStatsRow())
        home.home_games += 1
        home.home_goals += match.home_score
        home.home_conceeded += match.away_score
        home.home_gd += margin
        away.away_games += 1
        away.away_goals += match.away_score
        away.away_conceeded += match.home_score
        away.away_gd += -margin

        if margin > 0:
            if margin > home.biggest_win_by:
                home.biggest_win_by = margin
                home.biggest_win = (
                    f"{match.home_score}-{match.away_score} vs "
                    f"{match.away_team} (H)"
                    )
            if margin > away.biggest_loss_by:
                away.biggest_loss_by = margin
                away.biggest_loss = (
                    f"{match.away_score}-{match.home_score} vs "
                    f"{match.home_team} (A)"
                )

        elif margin < 0:
            if -margin > home.biggest_loss_by:
                home.biggest_loss_by = -margin
                home.biggest_loss = (
                    f"{match.home_score}-{match.away_score} vs "
                    f"{match.away_team} (H)"
                )
            if -margin > away.biggest_win_by:
                away.biggest_win_by = -margin
                away.biggest_win = (
                    f"{match.away_score}-{match.home_score} vs "
                    f"{match.home_team} (A)"
                )
    return total


def calculate_stats(standings: Iterable[StandingRow], matches: Iterable[SeasonMatch]) -> list[StatsRow]:
    match_rows = list(matches)
    clean_sheets = calculate_clean_sheets(match_rows)
    venue_stats = calculate_by_home_away(match_rows)
    sorted_standings = sorted(standings, key=lambda item: item.position)
    team_stats = []

    for row in sorted_standings:
        venue = venue_stats.get(row.team_id, MatchStatsRow())

        stats = StatsRow(
            team_id=row.team_id,
            team_name=row.team_name,
            team_tla=row.team_tla,
            crest=row.crest,
            position=row.position,
            match_count=row.played_games,
            avg_gf=average(row.goals_for, row.played_games),
            avg_gc=average(row.goals_against, row.played_games),
            avg_h_gf=average(venue.home_goals, venue.home_games),
            avg_h_gc=average(venue.home_conceeded, venue.home_games),
            avg_a_gf=average(venue.away_goals, venue.away_games),
            avg_a_gc=average(venue.away_conceeded, venue.away_games),
            clean_sheets=clean_sheets.get(row.team_id, 0),
            wins=row.won,
            draws=row.draw,
            losses=row.lost,
            home_gd=venue.home_gd,
            away_gd=venue.away_gd,
            biggest_win=venue.biggest_win,
            biggest_loss=venue.biggest_loss,
        )

        team_stats.append(stats)

    return team_stats




