import pandas as pd
from pandas.testing import assert_frame_equal

from exercises.ex6 import (fun_total_goals,
                           fun_total_goals_by_team,
                           fun_summary_1996_2025)


def test_fun_total_goals():
    data = pd.DataFrame(
        {
            "FTHG": [5, 2, 0],
            "FTAG": [0, 0, 3],
        }
    )

    assert fun_total_goals(data) == (7, 3, 10)

def test_fun_total_goals_by_team():
    data = pd.DataFrame({
            "HomeTeam": ["Terrassa", "Sabadell", "Cerdanyola"],
            "AwayTeam": ["Sabadell", "Cerdanyola", "Terrassa"],
            "FTHG": [5, 2, 0],
            "FTAG": [0, 0, 3]
        })

    expected_home_goals_by_team = pd.DataFrame(
        {"home_goals_by_team": [5, 2, 0]},
        index=["Terrassa", "Sabadell", "Cerdanyola"]
    )

    expected_away_goals_by_team = pd.DataFrame(
        {"away_goals_by_team": [0, 0, 3]},
        index=["Sabadell", "Cerdanyola", "Terrassa"]
    )

    expected_total_goals_by_team = pd.DataFrame(
        {"total_goals_by_team": [8, 2, 0]},
        index=["Terrassa", "Sabadell", "Cerdanyola"]
    )

    home_goals_by_team, away_goals_by_team, total_goals_by_team = fun_total_goals_by_team(data)

    assert_frame_equal(
        home_goals_by_team.sort_index(),
        expected_home_goals_by_team.sort_index(),
        check_names=False
    )
    assert_frame_equal(
        away_goals_by_team.sort_index(),
        expected_away_goals_by_team.sort_index(),
        check_names=False
    )
    assert_frame_equal(
        total_goals_by_team.sort_index(),
        expected_total_goals_by_team.sort_index(),
        check_names = False
    )

def test_fun_summary_1996_2025():
    total_points_by_team = pd.DataFrame(
        {"Punts totals": [6, 3, 0]},
        index=["Terrassa", "Sabadell", "Cerdanyola"]
    )

    home_goals_by_team = pd.DataFrame(
        {"home_goals_by_team": [5, 2, 0]},
        index=["Terrassa", "Sabadell", "Cerdanyola"]
    )

    away_goals_by_team = pd.DataFrame(
        {"away_goals_by_team": [3, 0, 0]},
        index=["Terrassa", "Sabadell", "Cerdanyola"]
    )

    total_goals_by_team = pd.DataFrame(
        {"total_goals_by_team": [8, 2, 0]},
        index=["Terrassa", "Sabadell", "Cerdanyola"]
    )

    result = fun_summary_1996_2025(
        total_points_by_team,
        home_goals_by_team,
        away_goals_by_team,
        total_goals_by_team
    )

    expected = pd.DataFrame(
        {
            "Punts totals": [6, 3, 0],
            "home_goals_by_team": [5, 2, 0],
            "away_goals_by_team": [3, 0, 0],
            "total_goals_by_team": [8, 2, 0],
        },
        index=["Terrassa", "Sabadell", "Cerdanyola"]
    )

    assert_frame_equal(result, expected)