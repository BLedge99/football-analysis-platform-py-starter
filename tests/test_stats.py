from app.lib.stats import calculate_clean_sheets, calculate_stats, calculate_by_home_away
from app.store.football_store import SeasonMatch, StandingRow


def create_test_match(home_id: int, away_id: int, home_score: int, away_score: int) -> SeasonMatch:
    return SeasonMatch(
        matchday=1,
        utc_date="2025-08-01T15:00:00Z",
        home_team_id=home_id,
        away_team_id=away_id,
        home_team=f"Team {home_id}",
        away_team=f"Team {away_id}",
        home_score=home_score,
        away_score=away_score,
    )


def standing(
    team_id: int,
    *,
    position: int,
    played: int,
    won: int,
    draw: int,
    lost: int,
    goals_for: int,
    goals_against: int,
) -> StandingRow:
    return StandingRow(
        team_id=team_id,
        team_name=f"Team {team_id}",
        team_short_name=None,
        team_tla=None,
        crest=None,
        position=position,
        played_games=played,
        won=won,
        draw=draw,
        lost=lost,
        points=won * 3 + draw,
        goals_for=goals_for,
        goals_against=goals_against,
        goal_difference=goals_for - goals_against,
    )


def test_clean_sheets() -> None:
    matches = [
        create_test_match(1, 2, 2, 0),
        create_test_match(3, 4, 0, 0),
        create_test_match(5, 6, 1, 2),
    ]
    assert calculate_clean_sheets(matches) == {1: 1, 2: 0, 3: 1, 4: 1, 5: 0, 6: 0}


def test_stats() -> None:
    standings = [
        standing(
            1,
            position=2,
            played=2,
            won=1,
            draw=1,
            lost=0,
            goals_for=3,
            goals_against=1,
        ),
        standing(
            2,
            position=1,
            played=2,
            won=1,
            draw=1,
            lost=0,
            goals_for=1,
            goals_against=3,
        ),
    ]
    matches = [create_test_match(1, 2, 2, 0), create_test_match(2, 1, 1, 1)]

    rows = calculate_stats(standings, matches)

    assert [row.team_id for row in rows] == [2, 1]

    leader = rows[0]
    assert leader.team_name == "Team 2"
    assert leader.match_count == 2
    assert leader.avg_gf == 0.5
    assert leader.avg_gc == 1.5
    assert leader.clean_sheets == 0
    assert (leader.wins, leader.draws, leader.losses) == (1, 1, 0)

    second = rows[1]
    assert second.avg_gf == 1.5
    assert second.avg_gc == 0.5
    assert second.clean_sheets == 1


def test_no_matches() -> None:
    rows = calculate_stats(
        [
            standing(
                9,
                position=1,
                played=0,
                won=0,
                draw=0,
                lost=0,
                goals_for=0,
                goals_against=0,
            )
        ],
        [],
    )

    assert rows[0].avg_gf == 0.0
    assert rows[0].avg_gc == 0.0
    assert rows[0].clean_sheets == 0


def test_no_standings() -> None:
    assert calculate_stats([], []) == []


def test_biggest_win() -> None:

    matches = [
        create_test_match(1, 2, 2, 0),
        create_test_match(1, 3, 3, 2),
        create_test_match(1, 4, 0, 3),
        create_test_match(4, 1, 4, 2),
    ]

    result_dict = calculate_by_home_away(matches)

    assert result_dict[1].biggest_win_by == 2
    assert result_dict[1].biggest_loss_by == 3
    assert result_dict[2].biggest_win_by == -1
    assert result_dict[2].biggest_loss_by == 2
    assert result_dict[3].biggest_win_by == -1
    assert result_dict[3].biggest_loss_by == 1
    assert result_dict[4].biggest_win_by == 3
    assert result_dict[4].biggest_loss_by == -1

    assert result_dict[1].biggest_win == "2-0 vs Team 2 (H)"


def test_average_home_away_goals() -> None:
    standings = [
        standing(
            1,
            position=1,
            played=6,
            won=2,
            draw=3,
            lost=1,
            goals_for=9,
            goals_against=6,
        )
    ]
    matches = [
        create_test_match(2, 1, 0, 1),
        create_test_match(3, 1, 2, 2),
        create_test_match(4, 1, 1, 0),
        create_test_match(1, 3, 1, 1),
        create_test_match(1, 2, 4, 1),
        create_test_match(1, 4, 1, 1),
    ]

    rows = calculate_stats(standings, matches)

    assert rows[0].avg_a_gf == 1.0
    assert rows[0].avg_a_gc == 1.0
    assert rows[0].avg_h_gf == 2.0
    assert rows[0].avg_h_gc == 1.0
