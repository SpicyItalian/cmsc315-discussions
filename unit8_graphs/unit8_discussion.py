"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    if start not in graph:
        return []

    queue = deque([start])
    visited = {start}
    order = []

    # A first-in, first-out queue processes each level before the next.
    # DFS uses a stack or recursion to follow one branch before backtracking.
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                # Mark neighbors as soon as they are queued so paths that
                # meet at the same node do not add it twice.
                visited.add(neighbor)
                # Every neighbor is one hop farther along the current path.
                queue.append(neighbor)

    return order


def dfs(graph, start):
    """Return title order by following one branch at a time."""
    if start not in graph:
        return []

    visited = set()
    order = []

    def visit(title):
        # Mark the title before exploring so a cycle cannot revisit it.
        visited.add(title)
        order.append(title)
        for neighbor in graph[title]:
            if neighbor not in visited:
                # Finish this neighbor's branch before trying the next one.
                visit(neighbor)

    visit(start)
    return order


def main():
    print("=== UNIT 8: STREAMING RECOMMENDATIONS WITH BFS AND DFS ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    # TODO: Create and display a graph.
    # Each node is a fictional title. An edge means the titles share a
    # genre, cast member, or audience preference. Similarity is mutual.
    graph = {
        "Signal Coast": ["Harbor Files", "Shoreline Stories"],
        "Harbor Files": ["Signal Coast", "City Signals"],
        "Shoreline Stories": ["Signal Coast", "City Signals"],
        "City Signals": ["Harbor Files", "Night Watch", "Shoreline Stories"],
        "Night Watch": ["City Signals", "Midnight Frequencies"],
        "Midnight Frequencies": ["Night Watch"],
    }
    for title, neighbors in graph.items():
        print(f"{title}: {', '.join(neighbors)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS AND DFS TRAVERSAL ===")
    # TODO: Perform and explain BFS traversal.
    start = "Signal Coast"
    # BFS checks directly related titles before more distant ones. DFS can
    # reach a distant title before checking all of the direct connections.
    print(f"Previously watched title: {start}")
    print("Original BFS:", " -> ".join(bfs(graph, start)))
    print("Original DFS:", " -> ".join(dfs(graph, start)))
    print("BFS visits Shoreline Stories before Midnight Frequencies.")
    print("DFS follows the Harbor Files branch and visits them in the opposite order.")

    # A newly identified shared cast member creates a two-way connection.
    new_match = "Midnight Frequencies"
    graph[start].append(new_match)
    graph[new_match].append(start)
    print(f"Added a shared-cast connection: {start} <-> {new_match}")
    print("Updated BFS:", " -> ".join(bfs(graph, start)))
    print("Updated DFS:", " -> ".join(dfs(graph, start)))
    print("BFS now finds Midnight Frequencies among the direct matches.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    # TODO: Demonstrate and explain edge cases.
    # A new release with no similarity links can only reach itself.
    graph["Solo Premiere"] = []
    # A self-loop points back to the same title. Both algorithms skip repeats.
    loop_graph = {"Encore": ["Encore"]}
    for label, test_graph, seed in (
        ("Isolated title (only the seed is reachable)", graph, "Solo Premiere"),
        ("Missing title (nothing to visit)", graph, "Unknown Title"),
        ("Empty catalog (nothing to visit)", {}, start),
        ("Self-loop (the title appears once)", loop_graph, "Encore"),
    ):
        print(f"{label}: BFS {bfs(test_graph, seed)}, DFS {dfs(test_graph, seed)}")



if __name__ == "__main__":
    main()
