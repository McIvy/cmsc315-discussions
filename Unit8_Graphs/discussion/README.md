# Unit 8 Discussion: Breadth-First Search

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

In `unit8_discussion.py` I implemented `bfs` and tested it inside a structured `main` block. I modeled a smart meal-planning workflow as a graph and used BFS to show the order in which its tasks became reachable.

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.

## How to Run

```bash
python3 unit8_discussion.py
```

Run it from this folder. No extra packages are needed because the program only uses `deque` from the standard library.

## How It Works

BFS explored the graph in layers. It visited the start node first, then every node one step away, then every node two steps away, and so on. A queue made this possible. The queue was first-in, first-out, so nodes discovered earlier were always processed before nodes discovered later. That guaranteed all nodes at level N were finished before any node at level N + 1 began.

The `bfs` function started by placing the start node in a `deque` and in a `visited` set. Each loop removed the oldest node from the front of the queue and added it to the traversal order. Then it looked at that node's neighbors. Every neighbor that was not already in the visited set was marked visited and added to the back of the queue. Marking a node visited at the moment it was queued, and not when it was removed, kept a node from being queued twice when two different nodes pointed to it. The visited set also prevented infinite loops on graphs with cycles. The loop ended when the queue was empty, and the function returned the list of nodes in the order they were visited.

## Design Approach

I stored the graph as a Python dictionary used as an adjacency list. Each key was a task in a meal-planning and grocery-ordering workflow, and its value was the list of tasks that the key unlocked. The graph was directed, because a workflow dependency only goes one way. Scanning the pantry leads to checking dietary restrictions, but not the other way around. The graph had eight nodes and several branches that merged again, which made the level-by-level behavior easy to see.

| Level | Tasks |
|---|---|
| 0 | Scan Pantry Inventory |
| 1 | Check Dietary Restrictions, Match Recipes |
| 2 | Filter Allergens, Generate Grocery List |
| 3 | Build Store Cart, Compare Store Prices |
| 4 | Schedule Delivery |

The `bfs` function began with a guard clause. If the graph was empty or the start node was missing, it returned an empty list so the program never raised a `KeyError`. It also used `graph.get(current, [])` so a node with no entry would not crash the loop. The function returned a list and printed nothing, which let `main` display the results in whatever format was clearest.

In `main` I printed the graph first, then ran BFS from Scan Pantry Inventory. I then added a new node, Apply Digital Coupons, connected it from Compare Store Prices, and connected it onward to Schedule Delivery. I ran BFS again to show how one new node and two edges changed the result.

## BFS Traversal

From Scan Pantry Inventory, BFS visited the tasks in this order.

```
Scan Pantry Inventory -> Check Dietary Restrictions -> Match Recipes -> Filter Allergens -> Generate Grocery List -> Build Store Cart -> Compare Store Prices -> Schedule Delivery
```

Match Recipes and Generate Grocery List were each reachable by two different routes, but each appeared only once because the visited set blocked the second visit. After I added Apply Digital Coupons, the new order was the same with one extra node at the end.

```
Scan Pantry Inventory -> Check Dietary Restrictions -> Match Recipes -> Filter Allergens -> Generate Grocery List -> Build Store Cart -> Compare Store Prices -> Schedule Delivery -> Apply Digital Coupons
```

One result surprised me. Apply Digital Coupons came after Schedule Delivery even though the coupons step feeds into delivery. BFS orders nodes by their distance from the start and not by their dependencies. Schedule Delivery was already reachable in four steps through Build Store Cart, so it was visited before the coupons node was reached.

## Edge Cases

I tested four edge cases and explained each one in the code comments and program output.

| Case | Example | What happened |
|---|---|---|
| Different start node | Generate Grocery List | BFS visited only the nodes reachable from there. The earlier tasks, such as scanning the pantry, were skipped. |
| Disconnected node | Sync Smart Fridge | The node had no incoming edge from the main workflow, so BFS never reached it and left it out of the result. |
| Missing start node | Order Takeout | The guard clause returned an empty list and no `KeyError` occurred. |
| Empty graph | `{}` | The guard clause returned an empty list right away. |

Starting from Generate Grocery List, the traversal order was Generate Grocery List, Build Store Cart, Compare Store Prices, Schedule Delivery, and Apply Digital Coupons. The disconnected node showed an important limit. BFS only finds what is reachable from the start node, so a full-graph visit would need a separate loop that restarts BFS from every unvisited node.

## Real-World Application

The same pattern appears in many workflow and dependency systems. Task schedulers, build pipelines, and AI agent workflows all use a graph where finishing one step unlocks the next ones. My meal-planning example was a small version of this. Each task was a node, and BFS showed which tasks became available at each stage once the earlier stages were done. A grocery-ordering agent could use that to run independent tasks in the same level at the same time, such as building a cart and comparing store prices.

BFS also fits any problem where the nearest result matters most. In an unweighted graph, it finds the fewest steps between two nodes. This is why it is used for shortest-hop routing in networks, for finding the closest connection in a social network, and for finding the content closest to a user in a recommendation system.

## Performance Analysis

BFS visited each node once and looked at each edge once, so its time was O(V + E), where V was the number of nodes and E was the number of edges. The queue and visited set could each hold up to V nodes, so the extra memory was O(V). The `deque` mattered here. Removing from the front of a Python list takes O(n), but `popleft()` on a `deque` takes O(1), which kept the whole traversal linear.

## BFS vs. DFS

BFS and Depth-First Search (DFS) both visited every reachable node once, but they chose the next node differently. BFS used a queue and fanned out one layer at a time. DFS used a stack, or recursion, and followed one branch as far as it could before backing up to try another. BFS used more memory on wide graphs because a whole layer could sit in the queue. DFS used more memory on deep graphs because a long path could sit on the stack.

| | BFS | DFS |
|---|---|---|
| Data structure | Queue (FIFO) | Stack or recursion (LIFO) |
| Visit order | Level by level | One branch at a time |
| Shortest path (unweighted) | Yes | No |
| Best for | Nearest results, fewest steps | Exhaustive paths, cycle detection, backtracking |

BFS is the better choice when the closest results matter most. It checks every direct neighbor before it goes any further. This makes it good for finding the fewest steps between two nodes. In the streaming recommendation example from the assignment, BFS would find the most popular titles among a user's close connections first.

DFS is the better choice when one path needs to be followed all the way to the end. It goes deep into a single branch before it backs up to try another. This makes it good for exploring every possible path, finding cycles, and following a chain of related items. In that same example, DFS would follow a chain of similar genres down to a niche title.

The choice depends on the problem. If the answer is likely near the start, BFS finds it sooner. If the answer is likely far from the start or every path must be explored, DFS fits better.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

## Reflection

Building the meal-planning workflow reinforced how a FIFO queue and a visited set work together to guarantee level-by-level traversal without reprocessing nodes. Testing edge cases like a disconnected node ("Sync Smart Fridge") also highlighted how reachability behaves when tasks lack incoming edges.

One small challenge came up when adding the "Apply Digital Coupons" node. I initially expected it to appear right after "Compare Store Prices," yet BFS processed "Schedule Delivery" first. Because "Build Store Cart" was processed just before "Compare Store Prices," it had already queued "Schedule Delivery," so the coupons node joined the queue behind it. Tracing the queue state layer by layer made the execution order clear and confirmed the logic was sound.

In practice, BFS uses a queue to find paths with the fewest steps, though wide graphs demand significant memory to hold frontier nodes. It fits well for finding closest connections, like mutual friends on a social network. Conversely, DFS relies on a stack to plunge deep down a single branch before backtracking, which consumes more memory on deep graphs. DFS is better suited for following a dependency chain to a niche result, such as resolving nested software packages.

https://github.com/McIvy/cmsc315-discussions/tree/main/Unit8_Graphs/discussion