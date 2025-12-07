import networkx as nx
import matplotlib.pyplot as plt

def create_weighted_graph():
    """
    Створює зважений граф транспортної мережі міст.
    """
    G = nx.Graph()
    cities = ["Kyiv", "Lviv", "Kharkiv", "Odesa", "Dnipro", "Vinnytsia", "Uzhhorod"]
    G.add_nodes_from(cities)

    edges_with_weights = [
        ("Kyiv", "Lviv", 540), ("Kyiv", "Kharkiv", 480), ("Kyiv", "Odesa", 475),
        ("Kyiv", "Dnipro", 485), ("Kyiv", "Vinnytsia", 270),
        ("Lviv", "Vinnytsia", 360), ("Lviv", "Uzhhorod", 270),
        ("Kharkiv", "Dnipro", 220),
        ("Odesa", "Vinnytsia", 440),
        ("Dnipro", "Odesa", 460)
    ]
    G.add_weighted_edges_from(edges_with_weights)
    return G

def find_all_shortest_paths(graph):
    """
    Знаходить та виводить найкоротші шляхи між усіма парами вершин
    за допомогою алгоритму Дейкстри.
    """
    # `all_pairs_dijkstra_path` повертає генератор
    # Ключ - початкова вершина, значення - словник {кінцева_вершина: шлях}
    all_paths = dict(nx.all_pairs_dijkstra_path(graph))
    all_path_lengths = dict(nx.all_pairs_dijkstra_path_length(graph))

    print("--- Найкоротші шляхи між усіма містами (Алгоритм Дейкстри) ---")
    for start_node, paths in all_paths.items():
        print(f"\n--- Шляхи з міста {start_node}: ---")
        for end_node, path in paths.items():
            if start_node != end_node:
                length = all_path_lengths[start_node][end_node]
                print(f"  - До {end_node}: {' -> '.join(path)} (Відстань: {length} км)")

def visualize_weighted_graph(graph):
    """Візуалізує зважений граф."""
    plt.figure(figsize=(12, 10))
    pos = nx.spring_layout(graph, seed=42)
    nx.draw(graph, pos, with_labels=True, node_color='lightgreen', node_size=2500,
            edge_color='gray', font_size=12, font_weight='bold')
    
    # Додавання ваг ребер на візуалізацію
    edge_labels = nx.get_edge_attributes(graph, 'weight')
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)
    
    plt.title("Зважена транспортна мережа міст України")
    plt.show()


if __name__ == '__main__':
    G_weighted = create_weighted_graph()
    
    # Вивід найкоротших шляхів
    find_all_shortest_paths(G_weighted)
    
    # Візуалізація графа з вагами
    visualize_weighted_graph(G_weighted)
