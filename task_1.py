import networkx as nx
import matplotlib.pyplot as plt

def create_and_analyze_graph():
    """
    Створює, візуалізує та аналізує граф транспортної мережі міст.
    """
    G = nx.Graph()

    cities = ["Kyiv", "Lviv", "Kharkiv", "Odesa", "Dnipro", "Vinnytsia", "Uzhhorod"]
    G.add_nodes_from(cities)

    edges = [
        ("Kyiv", "Lviv"), ("Kyiv", "Kharkiv"), ("Kyiv", "Odesa"),
        ("Kyiv", "Dnipro"), ("Kyiv", "Vinnytsia"),
        ("Lviv", "Vinnytsia"), ("Lviv", "Uzhhorod"),
        ("Kharkiv", "Dnipro"),
        ("Odesa", "Vinnytsia"),
        ("Dnipro", "Odesa")
    ]
    G.add_edges_from(edges)


    print("--- Аналіз графа транспортної мережі ---")
    print(f"Кількість вершин (міст): {G.number_of_nodes()}")
    print(f"Кількість ребер (доріг): {G.number_of_edges()}")
    print("\nСтупінь кожної вершини:")
    for city in G.nodes():
        print(f"  - {city}: {G.degree[city]}")


    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=2500,
            edge_color='gray', font_size=12, font_weight='bold')
    plt.title("Транспортна мережа міст України")
    plt.show()

if __name__ == '__main__':
    create_and_analyze_graph()
