# Importem les llibreries necessàries
import pandas as pd
import matplotlib.pyplot as plt
import config

def load_and_eda(file: str) -> pd.DataFrame:
    """Carrega un conjunt de dades, elimina les columnes vinculades
    a la mitja part i mostra informació bàsica.

    El paràmetre és la ruta d'un arxiu CSV.

    La funció retorna el nou DataFrame.
    """

# Definim l'objecte data segons l'arxiu de la ruta específicada
    data = pd.read_csv(file)

# Eliminem les columnes que no s'utilitzaran
    data = data.drop(["HTHG", "HTAG", "HTR"], axis=1)

# Mostrem informació general del DataFrame
    print("Primers valors del conjunt de dades esmenat:")
    print(data.head())

    print("\nÚltims valors del conjunt de dades esmenat:")
    print(data.tail())

    print("\nInformació general del conjunt de dades esmenat:")
    print(data.info())

    print("\nValors descriptius de les variables numèriques del "
          "conjunt de dades esmenat:")
    print(data.describe())

    return data


def plot_home_away_goals(data: pd.DataFrame) -> None:
    """Genera un diagrama de caixa amb els gols marcats pels equips
    que juguen a casa i els que juguen a fora i el
    guarda com imatge a una carpeta.

    El paràmetre és el DatasFrame que conté les dades.

    La funció no retorna res, només guarda la imatge del gràfic.
    """
# Creem una figura d'un boxplot amb les dades de dues columnes
    plt.figure(figsize=(8, 6))

    plt.boxplot(
        [data["FTHG"], data["FTAG"]],
        tick_labels=["Gols a casa", "Gols a fora"],
    )

    plt.title("Distribució de gols a casa i a fora")
    plt.ylabel("Nombre de gols")
    plt.grid(linestyle="--", alpha=0.4)

# Guardem la imatge a la carpeta img amb el nom associat a config.
    plt.savefig(f"img/grafica_ex1_{config.nom_alumne}_{config.date_time}.png")
    plt.close()