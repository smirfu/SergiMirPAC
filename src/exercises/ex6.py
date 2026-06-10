import pandas as pd
import matplotlib.pyplot as plt
import config

def fun_total_goals(data: pd.DataFrame) -> tuple[int, int, int]:
    """Genera una tupla de tres valors, total de gols a casa,
    total de gols visitants i total de gols.

    El paràmetre és el DataFrame amb les dades de la lliga.

    Retorna una tupla amb tres valors numèrics.
    """

# Definim els goals totals dels equips jugant de local,
# els dels equips de visitants i el total de gols.
    home_goals = data["FTHG"].sum()
    away_goals = data["FTAG"].sum()
    total_goals = home_goals + away_goals

    return home_goals, away_goals, total_goals

def fun_total_goals_by_team(data: pd.DataFrame) \
        -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Genera una tupla de tres DataFrames amb dades de
    totals de gols segons equip local, visitant i combinat.

    El paràmetre és el DataFrame amb dades de la lliga.

    Retorna una tupla amb els tres Dataframes.
    """

# Definim els gols totals per cada equip de locals
    home_goals_by_team = (
        data.groupby("HomeTeam")["FTHG"]
        .sum()
        .to_frame("home_goals_by_team")
    )

# El mateix pels equips de visitants
    away_goals_by_team = (
        data.groupby("AwayTeam")["FTAG"]
        .sum()
        .to_frame("away_goals_by_team")
    )

# Per últim, el total de gols per equip en general
    total_goals_by_team = (
            home_goals_by_team["home_goals_by_team"]
            + away_goals_by_team["away_goals_by_team"]
    ).to_frame("total_goals_by_team")

    return home_goals_by_team, away_goals_by_team, total_goals_by_team

def fun_summary_1996_2025(
        total_points_by_team: pd.DataFrame,
        home_goals_by_team: pd.DataFrame,
        away_goals_by_team: pd.DataFrame,
        total_goals_by_team: pd.DataFrame
    ) -> pd.DataFrame:
    """Genera un DataFrame amb les columnes concatenades dels
    quatre DataFrames de punts i gols per equips.

    Els quatre paràmetres són els quatre DataFrames a concatenar.

    Retorna un DataFrame amb quatre columnes.
    """

# Definim un DataFrame de resum concatenant les dades obtingudes anteriorment
    summary_1996_2025 = pd.concat(
        [
            total_points_by_team,
            home_goals_by_team,
            away_goals_by_team,
            total_goals_by_team
        ]
        , axis=1
    )

    return summary_1996_2025

def podium_summary(summary_1996_2025):
    """Genera un diagrama de barres en forma de pòdium.

    El paràmetre és el DataFrame concatenat de punts i gols per equips.

    La funció no retorna res, només guarda la imatge del gràfic.
    """

# Definim un podium amb els tres equips amb més puntuació
    podium = summary_1996_2025.sort_values(
        by="Punts totals",
        ascending=False
    ).head(3)

# Definim un objecte amb els noms dels equips únicament
    podium_teams = podium.index

# Generem una figura en forma de podi amb els equips a les
# posicions corresponents
    plt.figure(figsize=(8, 3))

    bars = plt.bar(
        [podium_teams[1], podium_teams[0], podium_teams[2]],
        [2, 3, 1],
        color=["#E6E6E6", "#FFD700", "#CD7F32"]

    )

    for bar, team in zip(
            bars, [podium_teams[1], podium_teams[0], podium_teams[2]]
    ):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.1,
            team,
            horizontalalignment="center",
        )

    plt.xticks([])
    plt.yticks([])
    plt.ylim(0, 3.5)

    plt.title("Pòdium lliga històrica 1995-2025")

    plt.savefig(f"img/grafica_ex6_{config.nom_alumne}_{config.date_time}.png")
    plt.close()


