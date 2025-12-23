import matplotlib.pyplot as plt
import networkx as nx

from my_graph import MY_GRAPH

# Extract positions into a dictionary for drawing
POS = nx.get_node_attributes(MY_GRAPH, 'pos')

# Set a title for the plot
plt.title("Batumi, Streets around Adjarabet Arena", fontsize=16)

# Draw nodes and edges
nx.draw(MY_GRAPH, POS, with_labels=True)

# Draw edge labels (weights)
EDGE_LABELS = nx.get_edge_attributes(MY_GRAPH, 'weight')
nx.draw_networkx_edge_labels(MY_GRAPH, POS, EDGE_LABELS, font_size=9)

plt.show()

print("\n=== GRAPH ANALYSIS ===\n")

print(f"Number of nodes: {MY_GRAPH.number_of_nodes()}")
print(f"Number of edges: {MY_GRAPH.number_of_edges()}")

print(f"\nIs the graph oriented: {MY_GRAPH.is_directed()}")
print(f"Is the graph weighted: {nx.is_weighted(MY_GRAPH)}")
print(f"Is the graph connected: {nx.is_connected(MY_GRAPH)}")

print(
    f"\nGraph density percent (how connected the graph is): {nx.density(MY_GRAPH)*100:.2f}%"
)

print("\nDegree of each node (how many connections each node has):")
DEGREES_RAW = MY_GRAPH.degree
if isinstance(DEGREES_RAW, nx.classes.reportviews.DegreeView):
    DEGREES = dict(DEGREES_RAW)

    for node, degree in DEGREES.items():
        print(f"  '{node}': {degree}")

    avg_degree = sum(DEGREES.values()) / MY_GRAPH.number_of_nodes()
    print(f"\nAverage degree: {avg_degree:.2f}")
else:
    print("ERROR: Unable to compute degrees.")

print("\n===================\n")
