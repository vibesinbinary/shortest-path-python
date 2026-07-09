
import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
stations = {
    1: "Saddar",
    2: "Tower",
    3: "Clifton",
    4: "DHA",
    5: "Gulshan",
    6: "Nazimabad",
    7: "Korangi",
    8: "Malir"
}
for i, name in stations.items():
    G.add_node(i, name=name)
edges = [
    (1, 2, {"time": 5, "distance": 3, "cost": 50}),
    (1, 3, {"time": 10, "distance": 6, "cost": 80}),
    (2, 5, {"time": 12, "distance": 7, "cost": 100}),
    (3, 4, {"time": 8, "distance": 5, "cost": 60}),
    (4, 5, {"time": 7, "distance": 4, "cost": 55}),
    (5, 6, {"time": 6, "distance": 3, "cost": 40}),
    (6, 7, {"time": 10, "distance": 6, "cost": 70}),
    (7, 8, {"time": 9, "distance": 5, "cost": 65}),
    (3, 8, {"time": 20, "distance": 12, "cost": 120})
]
for u, v, data in edges:
    G.add_edge(u, v, **data)
closed_edges = set()
def get_active_graph():
    H = G.copy()
    H.remove_edges_from(closed_edges)
    return H
def show_graph():
    H = get_active_graph()
    print("\n CURRENT NETWORK\n")
    for node in H.nodes:
        connections = list(H.neighbors(node))
        print(f"{stations[node]} -> {[stations[n] for n in connections]}")
    draw_graph(H)
def shortest_path():
    H = get_active_graph()
    print("\nStations:")
    for name in stations.values():
        print("-", name)
    s_name = input("\nEnter Source name: ").strip()
    d_name = input("Enter Destination name: ").strip()    
    s = None
    d = None
    for key, value in stations.items():
        if value.lower() == s_name.lower():
            s = key
        if value.lower() == d_name.lower():
            d = key
    if s is None or d is None:
        print(" Invalid station name")
        return
    print("\nChoose criteria:")
    print("1. Time")
    print("2. Distance")
    print("3. Cost")
    opt = input("Enter choice: ")
    if opt == "1":
        weight_type = "time"
    elif opt == "2":
        weight_type = "distance"
    elif opt == "3":
        weight_type = "cost"
    else:
        print("Invalid → default = time")
        weight_type = "time"
    path = nx.shortest_path(H, s, d, weight=weight_type)
    total = nx.shortest_path_length(H, s, d, weight=weight_type)
    print(f"\n Shortest Path ({weight_type} based):")
    print(" -> ".join(stations[i] for i in path))
    print(f"Total {weight_type}:", total)
    draw_graph(H, path, weight_type)
def close_route():
    print("\nAvailable routes:")
    for u, v in G.edges:
        print(f"{stations[u]} - {stations[v]}")
    u_input = input("From (Station Name): ").strip().lower()
    v_input = input("To (Station Name): ").strip().lower()
    u = None
    v = None
    for key, value in stations.items():
        if value.lower() == u_input:
            u = key
        if value.lower() == v_input:
            v = key

    if u is None or v is None:
        print(" Invalid station name")
        return
    closed_edges.add((u, v))
    closed_edges.add((v, u))
    print(f" Route closed: {stations[u]} - {stations[v]}")
def reopen_route():
    print("\nClosed routes:")
    for u, v in closed_edges:
        print(f"{stations[u]} - {stations[v]}")
    u_input = input("From (Station Name): ").strip().lower()
    v_input = input("To (Station Name): ").strip().lower()
    u = None
    v = None
    for key, value in stations.items():
        if value.lower() == u_input:
            u = key
        if value.lower() == v_input:
            v = key
    if u is None or v is None:
        print(" Invalid station name")
        return

    closed_edges.discard((u, v))
    closed_edges.discard((v, u))
    print(f" Route reopened: {stations[u]} - {stations[v]}")
def draw_graph(H, path=None, weight_type="time"):
    pos = nx.spring_layout(H, seed=42)
    plt.figure(figsize=(8, 6))
    nx.draw(
        H,
        pos,
        labels=stations,
        with_labels=True,
        node_color="lightblue",
        node_size=2000
    )
    edge_labels = {
        (u, v): d[weight_type] for u, v, d in H.edges(data=True)
    }
    nx.draw_networkx_edge_labels(H, pos, edge_labels=edge_labels)
    if path:
        edges_path = list(zip(path, path[1:]))
        nx.draw_networkx_edges(
            H,
            pos,
            edgelist=edges_path,
            width=3,
            edge_color="red"
        )
    plt.title(f"Transport Network ({weight_type.upper()})")
    plt.show()
while True:
    print("\n===== MENU =====")
    print("1. View graph")
    print("2. Find shortest path")
    print("3. Close route")
    print("4. Reopen route")
    print("5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        show_graph()
    elif choice == "2":
        shortest_path()
    elif choice == "3":
        close_route()
    elif choice == "4":
        reopen_route()
    elif choice == "5":
        break
    else:
        print("Invalid choice")
