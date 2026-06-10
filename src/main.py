# Importem la llibreria argparse per afegir arguments pel terminal
import argparse

# Importem les funcions creades als documents de cada exercici
from exercises.ex1 import (load_and_eda,
                           plot_home_away_goals)
from exercises.ex2 import (total_matches,
                           plot_matches_team_total)
from exercises.ex3 import (goals_distribution,
                           plot_goals_distribution)
from exercises.ex4 import (ftr,
                           plot_ftr)
from exercises.ex5 import add_points, fun_total_points, alltime_winner
from exercises.ex6 import (fun_total_goals,
                           fun_total_goals_by_team,
                           fun_summary_1996_2025,
                           podium_summary)
from exercises.ex7 import graf

# Definim el mètode principal pe executar els exercicis.
def main():
    """Executa cada exercici per ordre fins a arribar al marcat com argument -ex

    És el mètode per escollir quan s'executa el codi.

    No té retorn.
    """

# Definim l'objecte que estructura els arguments del terminal i
# la descripció de l'arxiu
    parser = argparse.ArgumentParser(
        description="Codi per executar els exercicis de la PAC a través "
                    "dels mòduls de funcions generats."
    )

# Afegim l'argument amb un rang d'opcions possibles i una etiqueta help
    parser.add_argument(
        "-ex",
        type=int,
        choices=range(1, 8),
        required=True,
        help="Nombre d'exercicis a executar de forma incremental, de l'1 al 7"
    )

# Definim el llistat d'arguments possibles i definim l'exercici
# que volem resoldre segons l'argument executat
    args = parser.parse_args()
    exercise_num = args.ex

# Definim les dues variables globals transversals a diferents mòduls
    data = None
    summary_1996_2025 = None

# Per a cada exercici, definim una funció amb totes les ordres concretes
# utilitzant les funcions dels mòduls
    # EXERCICI 1
    def ex1():
        nonlocal data

        print("\n\n\n\nEXERCICI 1\n")

        file = r"data/LaLiga_Matches.csv"
        data = load_and_eda(file)

        plot_home_away_goals(data)
        print("S'han guardat dos gràfics de caixa de nombre de gols "
              "(com a local i com a visitant) a la carpeta img/")

    # EXERCICI 2:
    def ex2():
        print("\n\nEXERCICI 2\n")

        print("10 primers equips per partits jugats:")
        print(total_matches(data).head(10))

        print("\nEquips que sempre han estat a primera divisió:")
        print(total_matches(data)[
                  total_matches(data)["Total matches"]
                  == total_matches(data)["Total matches"].max()]
              .index.to_list()
              )

        plot_matches_team_total(total_matches(data))
        print("\nS'ha guardat un gràfic de barres de la freqüència "
              "de partits jugats per equip a la carpeta img/")

    # EXERCICI 3:
    def ex3():
        print("\n\nEXERCICI 3\n")

        print("Distribucions de gols segons equip local o visitant:")
        print(goals_distribution(data))

        distr_goals_home, distr_goals_away = goals_distribution(data)

        plot_goals_distribution(distr_goals_home, distr_goals_away)
        print("\nS'ha guardat un gràfic de distribució de nombre de gols "
              "a la carpeta img/")

    # EXERCICI 4:
    def ex4():
        print("\n\nEXERCICI 4\n")

        ftr_data = ftr(data)

        print("Distribució de resultats dels partits:")
        print(ftr_data)

        print("\nPercentatge de partits guanyats per locals:")
        percent = (ftr_data["Nombre de resultats"]["Victòria Local"]
                   / ftr_data["Nombre de resultats"].sum() * 100)
        print(f"{percent:.2f}%")

        plot_ftr(ftr_data)
        print("S'ha guardat un gràfic de barres de tipus de resultats "
              "a la carpeta img/")

    # EXERCICI 5:
    def ex5():
        print("\n\nEXERCICI 5\n")

        print("Conjunt de dades amb columnes segons puntuació de la lliga:")
        print(add_points(data).head(10))

        print("\nEquips i la seva puntuació de lliga acumulada:")
        print(fun_total_points(data).head(10))

        print(f"\nEl guanyador de la lliga històrica és el "
              f"{alltime_winner(fun_total_points(data))}")

    # EXERCICI 6:
    def ex6():
        nonlocal summary_1996_2025

        print("\n\nEXERCICI 6\n")

        home_goals, away_goals, total_goals = fun_total_goals(data)
        print(f"Els gols totals d'equips locals són {home_goals}")
        print(f"Els gols totals d'equips visitants són {away_goals}")
        print(f"Els gols totals de tots els partits són {total_goals}")

        _, _, total_goals_by_team = fun_total_goals_by_team(data)
        print("\nAlguns dels equips i els gols totals que han marcat:")
        print(total_goals_by_team.head(10))

        total_points_by_team = fun_total_points(data)

        (home_goals_by_team,
         away_goals_by_team,
         total_goals_by_team) = fun_total_goals_by_team(data)

        summary_1996_2025 = fun_summary_1996_2025(
            total_points_by_team,
            home_goals_by_team,
            away_goals_by_team,
            total_goals_by_team
        ).head(10)

        print("\nAlguns dels equips i el resum de punts i gols que "
              "han marcat:")
        print(summary_1996_2025)

        podium_summary(summary_1996_2025)
        print("S'ha guardat una representació del pòdium a la carpeta "
              "img/")

    # EXERCICI 7:
    def ex7():
        print("\n\nEXERCICI 7\n")

        df_selected_teams = summary_1996_2025.sort_values(
            by="Punts totals",
            ascending=False
        ).head(5)

        selected_teams = df_selected_teams.index.to_list()

        graf(data, selected_teams)
        print(
            "S'ha guardat un gràfic de xarxa de partits jugats "
            "entre els cincs primers equips per puntuació a la "
            "carpeta img/")


# Llistem les funcions d'exercicis possibles i executem cada
# una fins a arribar al número de l'argument -ex

    exercises_functions = [ex1, ex2, ex3, ex4, ex5, ex6, ex7]

    for i in range(exercise_num):
        exercises_functions[i]()

# Executem el codi només si s'executa el fitxer directament,
# i no com mòdul d'un altre codi.
if __name__ == "__main__":
    main()