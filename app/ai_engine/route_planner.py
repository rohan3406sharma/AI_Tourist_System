# app/ai_engine/route_planner.py
# ─────────────────────────────────────────────────────────────
# GRAPH SEARCH ROUTE PLANNER
# Uses NetworkX to build a weighted graph from city_graph.json,
# then applies a greedy nearest-neighbour heuristic (a form of
# A*-inspired search) to find a near-optimal visiting order.
#
# Classical AI Concepts demonstrated:
#   • State-space graph representation
#   • Heuristic search (nearest-neighbour greedy)
#   • Shortest path (Dijkstra via networkx) between stops
# ─────────────────────────────────────────────────────────────

import json
import heapq
import math
import networkx as nx
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))
import config


def _load_graph() -> nx.Graph:
    """Build a weighted undirected graph from city_graph.json."""
    with open(config.CITY_GRAPH_PATH, "r") as f:
        data = json.load(f)

    G = nx.Graph()
    for node in data["nodes"]:
        G.add_node(node["id"], name=node["name"])
    for edge in data["edges"]:
        G.add_edge(edge["from"], edge["to"], weight=edge["distance"])

    return G


def _haversine_km(lat1, lon1, lat2, lon2) -> float:
    R = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    a = (math.sin((math.radians(lat2-lat1))/2)**2
         + math.cos(phi1)*math.cos(phi2)*math.sin((math.radians(lon2-lon1))/2)**2)
    return R * 2 * math.asin(math.sqrt(a))


def _nearest_neighbour_order(places: list[dict]) -> list[dict]:
    """
    Greedy nearest-neighbour TSP heuristic.

    Starting from the first place (highest-scored), repeatedly visit
    the geographically nearest unvisited place.  This is an O(n²)
    approximation of the optimal tour and a classic AI search strategy.
    """
    if not places:
        return []

    unvisited = places[:]
    ordered   = [unvisited.pop(0)]   # Start from top-scored place

    while unvisited:
        current = ordered[-1]
        # Find nearest unvisited neighbour by Haversine distance
        nearest = min(
            unvisited,
            key=lambda p: _haversine_km(
                current["latitude"], current["longitude"],
                p["latitude"],       p["longitude"]
            )
        )
        ordered.append(nearest)
        unvisited.remove(nearest)

    return ordered


def _shortest_path_distance(G: nx.Graph, id_a: int, id_b: int) -> float:
    """Return shortest path distance between two nodes (Dijkstra)."""
    try:
        return nx.shortest_path_length(G, id_a, id_b, weight="weight")
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return float("inf")


def optimise_route(places: list[dict]) -> list[dict]:
    """
    Main entry point: returns places in optimised visiting order.

    Algorithm:
      1. Load city graph.
      2. For places that appear as graph nodes, use Dijkstra-based
         distances to build a cost matrix.
      3. Apply nearest-neighbour heuristic on the cost matrix.
      4. Fall back to Haversine distance for places not in the graph.
    """
    if len(places) <= 1:
        return places

    G = _load_graph()

    # Map place id → graph node id (same id schema in our dataset)
    node_ids = set(G.nodes())
    in_graph  = [p for p in places if p["id"] in node_ids]
    not_graph = [p for p in places if p["id"] not in node_ids]

    if len(in_graph) >= 2:
        # Build distance matrix using Dijkstra
        n   = len(in_graph)
        dist_matrix = [[0.0]*n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i != j:
                    dist_matrix[i][j] = _shortest_path_distance(
                        G, in_graph[i]["id"], in_graph[j]["id"]
                    )

        # Nearest-neighbour on the matrix
        visited = [False] * n
        order   = [0]
        visited[0] = True

        for _ in range(n - 1):
            last = order[-1]
            next_node = min(
                (j for j in range(n) if not visited[j]),
                key=lambda j: dist_matrix[last][j]
            )
            order.append(next_node)
            visited[next_node] = True

        ordered_in_graph = [in_graph[i] for i in order]
    else:
        ordered_in_graph = in_graph

    # Append out-of-graph places via Haversine
    combined = ordered_in_graph + not_graph
    return _nearest_neighbour_order(combined) if not_graph else ordered_in_graph
