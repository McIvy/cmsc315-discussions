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

    # Safely handle an empty graph or a starting node that does not exist in the graph.
    if not graph or start not in graph:
        return []

    # Track visited nodes using a set so we never revisit the same step or get stuck in cycles.
    visited = set()

    # A queue (FIFO: First-In, First-Out) is used so that nodes discovered earlier
    # are processed before nodes discovered later. This guarantees level-by-level traversal.
    # By contrast, Depth-First Search (DFS) uses a stack (LIFO) or recursion to dive
    # as deep as possible down one branch before backtracking.
    queue = deque([start])
    visited.add(start)

    # Stores the exact sequence in which workflow steps/items are visited.
    traversal_order = []

    while queue:
        # Remove the oldest node from the front of the queue to explore the current level.
        current = queue.popleft()
        traversal_order.append(current)

        # Neighbors are added to the back of the queue so that all immediate dependencies
        # (current level) are finished before moving on to the next layer of tasks.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order


def main():
    print("\n=== UNIT 8: BREADTH-FIRST SEARCH ===\n")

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
    print("TODO: Create and display a graph.")

    # Domain: Smart Meal Planning & Grocery Ordering Agent
    # - Nodes (vertices) represent individual tasks/states in the meal-planning workflow.
    # - Directed edges represent workflow dependencies (which next tasks are unlocked
    #   or triggered once the current task completes).
    meal_planner_graph = {
        "Scan Pantry Inventory": ["Check Dietary Restrictions", "Match Recipes"],
        "Check Dietary Restrictions": ["Match Recipes", "Filter Allergens"],
        "Match Recipes": ["Generate Grocery List"],
        "Filter Allergens": ["Generate Grocery List"],
        "Generate Grocery List": ["Build Store Cart", "Compare Store Prices"],
        "Build Store Cart": ["Schedule Delivery"],
        "Compare Store Prices": ["Schedule Delivery"],
        "Schedule Delivery": []
    }

    for task, next_tasks in meal_planner_graph.items():
        print(f"  {task} -> {next_tasks}")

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

    print("\n\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    # Level 0: "Scan Pantry Inventory"
    # Level 1: "Check Dietary Restrictions", "Match Recipes"
    # Level 2: "Filter Allergens", "Generate Grocery List"
    # Level 3: "Build Store Cart", "Compare Store Prices"
    # Level 4: "Schedule Delivery"
    # BFS finishes every task at Level N before executing any task at Level N + 1.
    start_node = "Scan Pantry Inventory"
    order = bfs(meal_planner_graph, start_node)

    print(f"\nStarting from '{start_node}':")
    print("  Traversal Order:", " -> ".join(order))
    print("  Level 0 -> Scan Pantry Inventory")
    print("  Level 1 -> Check Dietary Restrictions, Match Recipes")
    print("  Level 2 -> Filter Allergens, Generate Grocery List")
    print("  Level 3 -> Build Store Cart, Compare Store Prices")
    print("  Level 4 -> Schedule Delivery")
    print("  Each task at a level was visited before any task at the next level.")
    
    print(
        "\nMatch Recipes and Generate Grocery List have two incoming edges but were visited"
        " once because of the visited set."
        )

    # Add a new node ("Apply Digital Coupons") and connect "Compare Store Prices" to it,
    # and connect it to "Schedule Delivery" to demonstrate how BFS updates the traversal.
    meal_planner_graph["Compare Store Prices"].append("Apply Digital Coupons")
    meal_planner_graph["Apply Digital Coupons"] = ["Schedule Delivery"]

    updated_order = bfs(meal_planner_graph, start_node)
    print("\nAfter adding 'Apply Digital Coupons' node and edges:")
    print("  Updated Traversal Order:", " -> ".join(updated_order))
    
    print(
        "\n'Apply Digital Coupons' was reached last because BFS orders nodes by distance "
    "from the start, not by dependency."
    )
    
    print(
        "'Schedule Delivery' was already queued through 'Build Store Cart' before the new node "
        "was discovered.\n"
        )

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

    print("\n=== EDGE CASE TESTS ===\n")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Start from a middle node ("Generate Grocery List")
    # What happens: BFS only visits nodes reachable from "Generate Grocery List",
    # skipping earlier upstream tasks like scanning the pantry or filtering allergens.
    mid_order = bfs(meal_planner_graph, "Generate Grocery List")
    print("1. Start from mid-workflow ('Generate Grocery List'):")
    print("   Result:", " -> ".join(mid_order))
    
    print(
        "\nUpstream tasks such as 'Scan Pantry Inventory' were skipped because they cannot "
        "be reached from this start node."
        )

    # Edge Case 2: Disconnected node in the graph ("Sync Smart Fridge")
    # What happens: Because "Sync Smart Fridge" has no incoming edges from
    # "Scan Pantry Inventory", BFS never reaches it from the main starting node.
    meal_planner_graph["Sync Smart Fridge"] = []
    disconnected_order = bfs(meal_planner_graph, "Scan Pantry Inventory")
    print("\n2. Disconnected node ('Sync Smart Fridge' added with no incoming edges):")
    print("   Result:", " -> ".join(disconnected_order))
    print("\n'Sync Smart Fridge' is omitted because no directed path reaches it.")

    # Edge Case 3: Missing start node ("Order Takeout")
    # What happens: The guard clause `start not in graph` catches the invalid node
    # and safely returns an empty list instead of raising a KeyError.
    missing_order = bfs(meal_planner_graph, "Order Takeout")
    print("\n3. Missing start node ('Order Takeout'):")
    print("   Result:", missing_order)
    print("\nThe guard clause returned an empty list, so no KeyError occurred.")

    # Edge Case 4: Empty graph
    # What happens: The guard clause `if not graph` immediately returns [] without crashing.
    empty_order = bfs({}, "Scan Pantry Inventory")
    print("\n4. Empty graph ({}):")
    print("   Result:", empty_order)
    print("\nThe guard clause returned an empty list right away, so the loop never ran.")
    print("\n")


if __name__ == "__main__":
    main()