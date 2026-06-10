import pandas as pd
import matplotlib.pyplot as plt
import config

def goals_distribution(data: pd.DataFrame) \
        -> tuple[pd.DataFrame, pd.DataFrame]:
    """Genera dos DataFrames, un amb les freqüències de partits
    en què hi ha un nombre de gols d'equip local i un amb
    equip visitant.

    El paràmetre és un DataFrame amb les dades de la lliga.

    Retorna un DataFrame amb cada nombre de gols possible com
    a índex.
    """

# Definim la distribució de gols en local contant els valors
# de la columna associada
    distr_goals_home = (data["FTHG"]
                        .value_counts()
                        .sort_index()
                        .to_frame("Home Distribution"))

# Fem el mateix amb els gols de visitants
    distr_goals_away = (data["FTAG"]
                        .value_counts()
                        .sort_index()
                        .to_frame("Away Distribution"))

    return distr_goals_home, distr_goals_away


def plot_goals_distribution(
        distr_goals_home: pd.DataFrame, distr_goals_away: pd.DataFrame
) -> None:
    """Genera un gràfic de línies amb la distribució de
    nombre de gols de locals i de visitants.

    Els paràmetres són els DataFrames de distribució de
    gols, un per gols locals i un per gols visitants.

    La funció no retorna res, només guarda la imatge del
    gràfic.
    """

    plt.figure(figsize=(8, 6))

    plt.plot(
        distr_goals_home.index,
        distr_goals_home["Home Distribution"],
        label="Gols en local"
    )
    plt.plot(
        distr_goals_away.index,
        distr_goals_away["Away Distribution"],
        label="Gols en visitant"
    )

    plt.title("Distribució de nombre de gols")
    plt.ylabel("Nombre de partits")
    plt.xlabel("Nombre de gols per partit")
    plt.xticks(distr_goals_home.index)
    plt.grid(linestyle="--", alpha=0.4)
    plt.legend()

    plt.savefig(f"img/grafica_ex3_{config.nom_alumne}_{config.date_time}.png")
    plt.close()


