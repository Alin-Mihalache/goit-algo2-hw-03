import networkx as nx
import matplotlib.pyplot as plt
from tabulate import tabulate
from colorama import init, Fore

# Initialize colorama for automatic color reset
init(autoreset=True)


def build_graph():
    """
    Function to build a directed graph that models a logistics network.
    The graph contains terminals, warehouses, and stores as nodes, and
    product flows between them as edges with given capacities.

    Returns:
        G (networkx.DiGraph): Directed graph with terminals, warehouses, and stores.
    """
    G = nx.DiGraph()

    # Graph edges with corresponding capacities
    edges = [
        ("Terminal 1", "Warehouse 1", 25),
        ("Terminal 1", "Warehouse 2", 20),
        ("Terminal 1", "Warehouse 3", 15),
        ("Terminal 2", "Warehouse 3", 15),
        ("Terminal 2", "Warehouse 4", 30),
        ("Terminal 2", "Warehouse 2", 10),
        ("Warehouse 1", "Store 1", 15),
        ("Warehouse 1", "Store 2", 10),
        ("Warehouse 1", "Store 3", 20),
        ("Warehouse 2", "Store 4", 15),
        ("Warehouse 2", "Store 5", 10),
        ("Warehouse 2", "Store 6", 25),
        ("Warehouse 3", "Store 7", 20),
        ("Warehouse 3", "Store 8", 15),
        ("Warehouse 3", "Store 9", 10),
        ("Warehouse 4", "Store 10", 20),
        ("Warehouse 4", "Store 11", 10),
        ("Warehouse 4", "Store 12", 15),
        ("Warehouse 4", "Store 13", 5),
        ("Warehouse 4", "Store 14", 10),
    ]

    # Add edges with capacities to the graph
    for u, v, capacity in edges:
        G.add_edge(u, v, capacity=capacity)

    return G


def calculate_max_flow(G, source, sink):
    """
    Function to compute the maximum flow in a directed graph
    between a given source and sink.

    Parameters:
        G (networkx.DiGraph): Directed graph with capacity edges.
        source (str): Source node (terminal).
        sink (str): Sink node (store).

    Returns:
        flow_value (int): Value of the maximum flow between source and sink.
        flow_dict (dict): Dictionary containing the flow distribution between nodes.
    """
    return nx.maximum_flow(G, source, sink)


def visualize_graph(G):
    """
    Function to visualize the directed graph using matplotlib.
    The graph displays terminals, warehouses, and stores with
    the capacity of flows between them.

    Parameters:
        G (networkx.DiGraph): Directed graph with capacity edges.
    """
    pos = nx.spring_layout(G, seed=42)  # Node positioning
    labels = nx.get_edge_attributes(G, "capacity")  # Capacities on edges

    # Create graph visualization
    plt.figure(figsize=(10, 6))
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=3000,
        node_color="lightblue",
        edge_color="gray",
        font_size=10,
    )
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    plt.title("Logistics Network Graph")
    plt.show()


def main():
    """
    Main function that builds the graph, calculates the maximum flows
    between terminals and stores, prints results in tabular form,
    and visualizes the graph.
    """
    G = build_graph()

    # List of sources and sinks
    sources = ["Terminal 1", "Terminal 2"]
    sinks = [
        "Store 1",
        "Store 2",
        "Store 3",
        "Store 4",
        "Store 5",
        "Store 6",
        "Store 7",
        "Store 8",
        "Store 9",
        "Store 10",
        "Store 11",
        "Store 12",
        "Store 13",
        "Store 14",
    ]

    # Variables for total maximum flow
    max_flow_value = 0
    final_flow = {}

    # Compute maximum flows between each terminal and store
    for source in sources:
        for sink in sinks:
            flow_value, flow_dict = calculate_max_flow(G, source, sink)
            max_flow_value += flow_value
            final_flow[(source, sink)] = flow_value

    # Print total maximum flow
    print(Fore.GREEN + f"\nTotal maximum flow in the network: {max_flow_value}")

    # Build table of flow distribution
    table_data = [
        [src, sink, flow] for (src, sink), flow in final_flow.items() if flow > 0
    ]
    print(Fore.CYAN + "\nFlow distribution table:")
    print(
        tabulate(
            table_data,
            headers=["Terminal", "Store", "Actual Flow (units)"],
            tablefmt="grid",
        )
    )

    # Visualize the graph
    visualize_graph(G)


if __name__ == "__main__":
    main()
