import matplotlib.pyplot as plt
import networkx as nx

G = nx.Graph()

# Batumi streets around Adjarabet Arena
STREETS = [
    # Starting intersection between the main streets
    ("Bagrationi St. - Tbel Abuseridze St. Intersection", {"pos": (0.0, 0.0)}),
    # Bagrationi St.
    ("Agmashenebeli St. Bottom", {"pos": (0.1, 0.005)}),
    ("Gen A. Abashidze St. Bottom", {"pos": (0.2, 0.02)}),
    ("Gudiashvili St. Bottom", {"pos": (0.3, 0.04)}),
    ("Juli Shartava Ave. Bottom", {"pos": (0.4, 0.06)}),
    # Tbel Abuseridze St.
    ("Agmashenebeli St. Top", {"pos": (0.01, 0.1)}),
    ("Gen A. Abashidze St. Top", {"pos": (0.12, 0.15)}),
    ("Gudiashvili St. Top", {"pos": (0.22, 0.20)}),
    ("Juli Shartava Ave. Top", {"pos": (0.32, 0.25)}),
]

# Define street connections (edges) with distances in general units
CONNECTIONS = [
    # Bagrationi St. connections until the Arena
    (
        "Bagrationi St. - Tbel Abuseridze St. Intersection",
        "Agmashenebeli St. Bottom",
        {"weight": 1.0},
    ),
    ("Agmashenebeli St. Bottom", "Gen A. Abashidze St. Bottom", {"weight": 1.2}),
    ("Gen A. Abashidze St. Bottom", "Gudiashvili St. Bottom", {"weight": 1.2}),
    ("Gudiashvili St. Bottom", "Juli Shartava Ave. Bottom", {"weight": 1.2}),
    # Tbel Abuseridze St. connections until the Arena
    (
        "Bagrationi St. - Tbel Abuseridze St. Intersection",
        "Agmashenebeli St. Top",
        {"weight": 1.5},
    ),
    ("Agmashenebeli St. Top", "Gen A. Abashidze St. Top", {"weight": 1.2}),
    ("Gen A. Abashidze St. Top", "Gudiashvili St. Top", {"weight": 1.2}),
    ("Gudiashvili St. Top", "Juli Shartava Ave. Top", {"weight": 1.2}),
    # Closing connection between the two main streets
    ("Agmashenebeli St. Bottom", "Agmashenebeli St. Top", {"weight": 1.2}),
    ("Gen A. Abashidze St. Bottom", "Gen A. Abashidze St. Top", {"weight": 1.4}),
    ("Gudiashvili St. Bottom", "Gudiashvili St. Top", {"weight": 1.6}),
    ("Juli Shartava Ave. Bottom", "Juli Shartava Ave. Top", {"weight": 2.0}),
]

# Add streets to the graph
G.add_nodes_from(STREETS)

# Add connections with weights (distances)
G.add_edges_from(CONNECTIONS)

# Extract positions into a dictionary for drawing
POS = nx.get_node_attributes(G, 'pos')

# Set a title for the plot
plt.title("Batumi, Streets around Adjarabet Arena", fontsize=16)

# Draw nodes and edges
nx.draw(G, POS, with_labels=True)

# Draw edge labels (weights)
EDGE_LABELS = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, POS, EDGE_LABELS, font_size=9)

plt.show()

# TODO analysis section below
