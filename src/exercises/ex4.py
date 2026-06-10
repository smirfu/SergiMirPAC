import pandas as pd
import matplotlib.pyplot as plt
import config

def ftr(data:pd.DataFrame) -> pd.DataFrame:
    """Genera un Dataframe amb les freqüències de cada resultat dels partits.

    El paràmetre és un DataFrame amb les dades de la lliga.

    Retorna un DataFrame amb cada tipus de resultat com a índex.
    """

# Generem el DataFrame de resultats contant cada un i canviant les etiquetes
    ftr_data = (
        data["FTR"]
        .value_counts()
        .rename(index={"H":"Victòria Local", "A":"Victòria Visitant", "D":"Empat"})
        .to_frame(name="Nombre de resultats")
    )

    return ftr_data

def plot_ftr(ftr_data:pd.DataFrame) -> None:
    """Genera un diagrama de barres sobre el DataFrame dels resultats de partit.

    El paràmetre és el DataFrame dels resultats de partit

    La funció no retorna res, només guarda la imatge del gràfic.
    """
    plt.figure(figsize=(8, 6))

    plt.bar(
        ftr_data.index,
        ftr_data["Nombre de resultats"],
        color=["green", "darkred", "darkblue"]
    )

    plt.title("Freqüència de victòries segons equip local o visitant")
    plt.ylabel("Nombre de partits")
    plt.xlabel("Resultats")
    plt.grid(axis="y",linestyle="-", alpha=0.4)


    plt.savefig(f"img/grafica_ex4_{config.nom_alumne}_{config.date_time}.png")
    plt.close()

