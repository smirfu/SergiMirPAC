import pandas as pd
import matplotlib.pyplot as plt
import config

def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    """Genera un DataFrame amb tots els equips i els partits
    jugats per cadascún.

    El paràmetre és el DataFrame amb les dades de la lliga.

    Retorna un DataFrame amb els equips com índex i el nombre de
    partits en la primera columna.
    """

# Definim els equips en total tant pels que juguen a casa
# com pels que juguen visitant
    teams = pd.concat([
        data['HomeTeam'],
        data['AwayTeam']
    ])

# El total de partits és el comptat de vegades que surt cada equip com fila
    matches_team_total = teams.value_counts().to_frame("Total matches")

    return matches_team_total


def plot_matches_team_total(matches_team_total: pd.DataFrame) -> None:
    """Genera un diagrama de barres amb el nombre de partits jugats
    per cadascún dels equips i guarda una imatge del
    gràfic a una carpeta.

    El paràmetre és un DataFrame amb el nombre de partits de cada equip.

    La funció no retorna res, només guarda la imatge del gràfic.
    """

    plt.figure(figsize=(8, 6))

    plt.bar(
        matches_team_total.index,
        matches_team_total["Total matches"]
    )

    plt.title("Freqüència de partits per equip")
    plt.ylabel("Nombre de partits")
    plt.xlabel("Equips")
    plt.xticks(rotation=90)
    plt.grid(axis="y", linestyle="-", alpha=0.4)

    plt.savefig(f"img/grafica_ex2_{config.nom_alumne}_{config.date_time}.png")
    plt.close()