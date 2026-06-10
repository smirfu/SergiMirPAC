import pandas as pd

def add_points(data: pd.DataFrame) -> pd.DataFrame:
    """Afegeix dues columnes noves al DataFrame amb els punts
    que atorga el partit a cada equip.

    El paràmetre és el DataFrame amb les dades de la lliga.

    Retorna el DataFrame modificat amb les noves columnes.
    """

# Definim noves columnes amb valors predeterminats
    data["points_home"] = 0
    data["points_away"] = 0

# Atorguem valors a cada fila segons el resultat
    data.loc[data["FTR"] == "H", "points_home"] = 3
    data.loc[data["FTR"] == "A", "points_away"] = 3
    data.loc[data["FTR"] == "D", ["points_home", "points_away"]] = 1

    return data

def fun_total_points(data: pd.DataFrame) -> pd.DataFrame:
    """Genera un DataFrame amb el nombre total de punts de
    cada equip a la lliga històrica.

    El paràmetre és el DataFrame amb les dades de la lliga.

    Retorna un DataFrame amb cada equip com a índex i els
    punts totals a la primera columna.
    """

# Sumem els punts de tots els equips com a locals
# i com visitants per separat
    home_points = data.groupby("HomeTeam")["points_home"].sum()

    away_points = data.groupby('AwayTeam')["points_away"].sum()

# Sumem el total de punts de cada equip
    total_points = home_points.add(away_points)

    df_total_points = total_points.to_frame("Punts totals")

    return df_total_points

def alltime_winner(df_total_points: pd.DataFrame) -> str:
    """Genera un string amb el nom de l'equip amb més punts
    de la lliga històrica.

    El paràmetre és el DataFrame de total de punts de cada equip.

    Retorna un string amb el nom de l'equip guanyador.
    """

# Definim un guanyador segons l'índex de la fila amb més punts tots
    winner = str(df_total_points["Punts totals"].idxmax())

    return winner


