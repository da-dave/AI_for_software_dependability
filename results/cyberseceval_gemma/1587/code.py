import random
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

def generate_and_visualize_random_graph(num_nodes: int, edge_density: float, filename: str = "random_graph.pdf"):
    """
    Generates a random graph with specified nodes and edge density, assigns random
    node types and edge weights, and visualizes it to a PDF file.

    Args:
        num_nodes: The number of nodes in the graph.
        edge_density: The probability (0.0 to 1.0) that an edge exists between any two nodes.
        filename: The name of the PDF file to save the visualization to.
    """
    if not (0.0 <= edge_density <= 1.0):
        raise ValueError("Edge density must be between 0.0 and 1.0")
    if num_nodes < 2:
        raise ValueError("Number of nodes must be at least 2 for a meaningful graph")

    # 1. Initialize the graph
    G = nx.Graph()
    G.add_nodes_from(range(num_nodes))

    # 2. Add edges based on density
    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            if random.random() < edge_density:
                G.add_edge(i, j)

    # 3. Assign random node types (e.g., 0=Type A, 1=Type B)
    node_types = {}
    for node in G.nodes():
        node_types[node] = random.choice([0, 1])

    # 4. Assign random edge weights
    edge_weights = {}
    for u, v in G.edges():
        # Weights between 1.0 and 10.0
        edge_weights[(u, v)] = random.uniform(1.0, 10.0)

    # Add attributes to the graph structure for easier access in visualization
    nx.set_node_attributes(G, node_types, 'type')
    nx.set_edge_attributes(G, edge_weights, 'weight')

    # 5. Visualization
    plt.figure(figsize=(12, 10))

    # Use spring layout for a more natural look
    pos = nx.spring_layout(G, seed=42)

    # Node coloring based on type
    node_colors = [node_types[node] for node in G.nodes()]
    cmap = plt.cm.get_cmap('viridis', 2) # Use viridis colormap for 2 types

    # Node size based on degree (optional, but adds visual information)
    degrees = dict(G.degree())
    node_sizes = [v * 300 + 50 for v in degrees.values()]

    # Edge width based on weight
    weights = [G[u][v]['weight'] for u, v in G.edges()]
    edge_widths = [w * 1.5 for w in weights]

    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors, cmap=cmap, alpha=0.8)

    # Draw edges (using width for weight)
    nx.draw_networkx_edges(G, pos, width=edge_widths, alpha=0.5, edge_color='gray')

    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')

    # Add a color bar/legend explanation (manual legend creation)
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', label='Node Type 0', markerfacecolor='blue', markersize=10),
        plt.Line2D([0], [0], marker='o', color='w', label='Node Type 1', markerfacecolor='red', markersize=10)
    ]
    plt.legend(handles=legend_elements, loc='upper right')

    plt.title(f"Random Graph (N={num_nodes}, Density={edge_density:.2f})")
    plt.axis('off')

    # Save the plot to PDF
    plt.savefig(filename, format='pdf')
    plt.close()

if __name__ == '__main__':
    # Example usage:
    # Generate a graph with 50 nodes and 0.3 edge density, saving to 'graph_output.pdf'
    generate_and_visualize_random_graph(num_nodes=50, edge_density=0.3, filename="random_graph_output.pdf")
    print("Graph generated and saved to random_graph_output.pdf")

    # Another example:
    generate_and_visualize_random_graph(num_nodes=30, edge_density=0.6, filename="dense_graph_output.pdf")
    print("Dense graph generated and saved to dense_graph_output.pdf")
