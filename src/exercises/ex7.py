import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import config

def graf(data: pd.DataFrame, selected_teams: list) -> None:
    """Genera un gràfic de nodes en xarxa on cada connexió
    és el nombre de partits jugats entre ambdós equips.

    Els paràmetres són el DataFrame amb les dades de la lliga
     i el llistat d'equips que es volen incloure com a nodes.

    La funció no retorna res, només guarda la imatge del gràfic.
    """

# Obtenim un DataFrame amb els partits jugats només pels
# equips d'una llista determinada entre ells
    filtered_data = data[
        data["HomeTeam"].isin(selected_teams)
        & data["AwayTeam"].isin(selected_teams)
        ]

# Definim un objecte de xarxa i hi afegim els equips
# com a nodes
    G = nx.Graph()
    G.add_nodes_from(selected_teams)

# Definim les connexions entre equips segons el nombre de vegades
# que es repeteix una agrupació entre dos equips en un ordre determinat
    connections = ((
        filtered_data.groupby(["HomeTeam", "AwayTeam"]))
                   .size()
                   .reset_index(name="matches")
                   )

    edge_weights = {}

# Definim cada vector de cada connexió
    for home_team, away_team, matches in zip(
            connections["HomeTeam"],
            connections["AwayTeam"],
            connections["matches"]
    ):

# Definim com un únic vector, independent de si cada equip juga
# de local o visitant en una connexió determinada
        edge = tuple(sorted([home_team, away_team]))

# Apliquem el nombre de partits totals de cada banda com el pes del vector
        edge_weights[edge] = edge_weights.get(edge, 0) + matches

    for (u, v), weight in edge_weights.items():
        G.add_edge(u, v, weight=weight)

# Generem la figura del gràfic de xarxa
    plt.figure(figsize=(10, 8))

    pos = nx.spring_layout(G, seed=100)

    nx.draw_networkx_nodes(G, pos, node_size=2500)
    nx.draw_networkx_labels(G, pos)

    nx.draw_networkx_edges(G, pos, width=2)

    edge_labels = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels
    )

    plt.title("Partits entre els cinc equips amb més puntuació")

    plt.savefig(f"img/grafica_ex7_{config.nom_alumne}_{config.date_time}.png")
    plt.close()


