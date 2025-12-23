from collections import deque

import networkx as nx

from my_graph import MY_GRAPH


def dfs_recursive(graph: nx.Graph, vertex: str, visited=None):
    if visited is None:
        visited = set()
    visited.add(vertex)
    print("- " + vertex)
    for neighbor in graph.neighbors(vertex):
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)


def bfs_recursive(graph: nx.Graph, queue: deque, visited=None):
    # Перевіряємо, чи існує множина відвіданих вершин, якщо ні, то ініціалізуємо нову
    if visited is None:
        visited = set()
    # Якщо черга порожня, завершуємо рекурсію
    if not queue:
        return
    # Вилучаємо вершину з початку черги
    vertex = queue.popleft()
    # Перевіряємо, чи відвідували раніше дану вершину
    if vertex not in visited:
        # Якщо не відвідували, друкуємо вершину
        print("- " + vertex)
        # Додаємо вершину до множини відвіданих вершин.
        visited.add(vertex)
        # Додаємо невідвіданих сусідів даної вершини в кінець черги.
        queue.extend(set(graph.neighbors(vertex)) - visited)
    # Рекурсивний виклик функції з тією ж чергою та множиною відвіданих вершин
    bfs_recursive(graph, queue, visited)


if __name__ == "__main__":
    START_NODE = "Bagrationi St. - Tbel Abuseridze St. Intersection"
    print("=== DEPTH-FIRST SEARCH (DFS) ORDER ===\n")
    dfs_recursive(MY_GRAPH, START_NODE)
    print("\n=== BREADTH-FIRST SEARCH (BFS) ORDER ===\n")
    bfs_recursive(MY_GRAPH, deque([START_NODE]))
