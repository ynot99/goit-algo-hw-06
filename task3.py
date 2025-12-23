import networkx as nx

from my_graph import MY_GRAPH


def dijkstra(graph: nx.Graph, start: str) -> dict[str, float]:
    # Ініціалізація відстаней та множини невідвіданих вершин
    distances = {vertex: float('infinity') for vertex in graph.nodes()}
    distances[start] = 0
    unvisited = list(graph.nodes())

    while unvisited:
        # Знаходження вершини з найменшою відстанню серед невідвіданих
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex])

        # Якщо поточна відстань є нескінченністю, то ми завершили роботу
        if distances[current_vertex] == float('infinity'):
            break

        for neighbor in graph.neighbors(current_vertex):
            # Отримуємо вагу ребра
            weight = graph[current_vertex][neighbor].get('weight', 1)
            distance = distances[current_vertex] + weight

            # Якщо нова відстань коротша, то оновлюємо найкоротший шлях
            if distance < distances[neighbor]:
                distances[neighbor] = distance

        # Видаляємо поточну вершину з множини невідвіданих
        unvisited.remove(current_vertex)

    return distances


if __name__ == "__main__":
    START_NODE = "Bagrationi St. - Tbel Abuseridze St. Intersection"
    result = dijkstra(MY_GRAPH, START_NODE)

    print(f"Найкоротші відстані від '{START_NODE}':")
    for vertex, distance in result.items():
        print(f"  {vertex}: {distance:<.2f}")
