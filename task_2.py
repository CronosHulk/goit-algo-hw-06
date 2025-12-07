import networkx as nx
from collections import deque


def create_base_graph():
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
    return G

def dfs_path(graph, start, goal):
    """Знаходить шлях за допомогою DFS (пошук у глибину)."""
    stack = [(start, [start])]
    visited = {start}
    while stack:
        (vertex, path) = stack.pop()
        for neighbor in set(graph.neighbors(vertex)) - visited:
            if neighbor == goal:
                return path + [neighbor]
            visited.add(neighbor)
            stack.append((neighbor, path + [neighbor]))
    return None

def bfs_path(graph, start, goal):
    """Знаходить шлях за допомогою BFS (пошук у ширину)."""
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        (vertex, path) = queue.popleft()
        for neighbor in set(graph.neighbors(vertex)) - visited:
            if neighbor == goal:
                return path + [neighbor]
            visited.add(neighbor)
            queue.append((neighbor, path + [neighbor]))
    return None

if __name__ == '__main__':
    G = create_base_graph()
    start_node = "Uzhhorod"
    end_node = "Kharkiv"

    print(f"--- Пошук шляхів з '{start_node}' до '{end_node}' ---")

    path_dfs = dfs_path(G, start_node, end_node)
    print(f"Шлях знайдений за допомогою DFS: {path_dfs}")

    path_bfs = bfs_path(G, start_node, end_node)
    print(f"Шлях знайдений за допомогою BFS: {path_bfs}")

    print("\n--- Порівняння результатів ---")
    print("DFS (Пошук у глибину) намагається йти якомога 'глибше' по одній гілці.")
    print("Він досліджує один шлях до кінця, перш ніж повернутися і спробувати інший.")
    print("Тому шлях DFS може бути довшим, але він знаходить його, заглиблюючись у структуру графа.")
    print("\nBFS (Пошук у ширину) досліджує всіх сусідів поточного вузла, перш ніж рухатися на наступний рівень.")
    print("Це гарантує, що знайдений шлях буде найкоротшим з точки зору кількості ребер (кроків).")
    print(f"У нашому випадку, шлях BFS ({len(path_bfs)-1} кроки) є оптимальним за кількістю міст, які треба проїхати.")

