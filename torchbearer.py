"""
CS 460 – Algorithms: Final Programming Assignment
The Torchbearer

Student Name: Luke Files
Student ID:   130150641

INSTRUCTIONS
------------
- Implement every function marked TODO.
- Do not change any function signature.
- Do not remove or rename required functions.
- You may add helper functions.
- Variable names in your code must match what you define in README Part 5a.
- The pruning safety comment inside _explore() is graded. Do not skip it.

Submit this file as: torchbearer.py
"""

import heapq


# =============================================================================
# PART 1
# =============================================================================

def explain_problem():
    """
    Returns
    -------
    str
        Your Part 1 README answers, written as a string.
        Must match what you wrote in README Part 1.
    """
    explanation = """
    - **Why a single shortest-path run from S is not enough:**
    _We must visit all relics in M._

    - **What decision remains after all inter-location costs are known:**
    _We must choose the shortest path from S to T that visits the nodes in M._

    - **Why this requires a search over orders (one sentence):**
    _Since we want to find the path to the next node that uses the shortest distance, we want to search through each distance in ascending order._
    """

    return explanation


# =============================================================================
# PART 2
# =============================================================================

def select_sources(spawn, relics, exit_node):
    """
    Parameters
    ----------
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    list[node]
        No duplicates. Order does not matter.
    """
    # set incase relics are at spawn
    sources = []
    sources.append(spawn)
    
    for r in relics:
        sources.append(r)

    return sources


def run_dijkstra(graph, source):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
        graph[u] = [(v, cost), ...]. All costs are nonnegative integers.
    source : node

    Returns
    -------
    dict[node, float]
        Minimum cost from source to every node in graph.
        Unreachable nodes map to float('inf').
    """
    distances = {}
    for n in graph:
        distances[n] = float('inf')

    distances[source] = 0

    # current minimum distance, node
    priority_queue = [(0, source)]

    while len(priority_queue) > 0:
        # get the node with smallest distances
        dist, u = heapq.heappop(priority_queue)

        if dist > distances[u]:
            continue

        for neighbor in graph.get(u, []):
            v = neighbor[0]
            w = neighbor[1]

            new_dist = dist + w
            if new_dist < distances[v]:
                distances[v] = new_dist
                heapq.heappush(priority_queue, (new_dist, v))
    # print(f"Distances from {source}: {distances}")
    return distances


def precompute_distances(graph, spawn, relics, exit_node):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    dict[node, dict[node, float]]
        Nested structure supporting dist_table[u][v] lookups
        for every source u your design requires.
    """
    # distances : {source: {node, cost}}
    dist_table = {}
    sources = select_sources(spawn, relics, exit_node)

    for node in sources:
        results = run_dijkstra(graph, node)
        dist_table[node] = results
    return dist_table


# =============================================================================
# PART 3
# =============================================================================

def dijkstra_invariant_check():
    """
    Returns
    -------
    str
        Your Part 3 README answers, written as a string.
        Must match what you wrote in README Part 3.
    """
    explanation = """
    ### Part 3a: What the Invariant Means
    - **For nodes already finalized (in S):**
    _The distance stored in these nodes is guaranteed to be the absolute minimum cost possible from the starting point with no shorter path available._

    - **For nodes not yet finalized (not in S):**
    _The current distance represents the best path found so far that only uses finalized nodes as intermediates._

    ### Part 3b: Why Each Phase Holds
    - **Initialization : why the invariant holds before iteration 1:**
    _Only the source nodes is at distance 0 with all others set to infinity, which is true because no other paths have been explored._

    - **Maintenance : why finalizing the min-dist node is always correct:**
    _All edge weights are nonnegative integersm any other path to this node with an unfinished vertex would be longer than the current._

    - **Termination : what the invariant guarantees when the algorithm ends:**
    _All reachable nodes have been moved into the finalized set, meaning every distance that we store is the true shortest._

    ### Part 3c: Why This Matters for the Route Planner
    _If the distances in the table are incorrect, the search engine makes sub-optimal routing decisions along the way or might choose a path that causes the torchbearer to run out of fuel._
    """
    return explanation


# =============================================================================
# PART 4
# =============================================================================

def explain_search():
    """
    Returns
    -------
    str
        Your Part 4 README answers, written as a string.
        Must match what you wrote in README Part 4.
    """
    explanation = """
    - **The failure mode:** _The greedy makes optimal choices that lead to sub-optimal results without backtracking._
    - **Counter-example setup:** _A graph where the distance from S to R1 is 5, S to R2 is 10, but R1 to R2 costs 100 and R2 to R1 costs 2._
    - **What greedy picks:** _Greedy sees R1 as 5 and picks that, then choosing R2 next because R1 is already discovered for a total cost of 105._
    - **What optimal picks:** _The optimal route considers all options and chooses to vistit R2 first at 10, then travels to R1 for a total cost of 12._
    - **Why greedy loses:** _Greedy has to choose the 100-cost edge in order to finish the collection of visiting all relics._
    """
    return explanation


# =============================================================================
# PARTS 5 + 6
# =============================================================================

def find_optimal_route(dist_table, spawn, relics, exit_node):
    """
    Parameters
    ----------
    dist_table : dict[node, dict[node, float]]
        Output of precompute_distances.
    spawn : node
    relics : list[node]
        Every node in this list must be visited at least once.
    exit_node : node
        The route must end here.

    Returns
    -------
    tuple[float, list[node]]
        (minimum_fuel_cost, ordered_relic_list)
        Returns (float('inf'), []) if no valid route exists.
    """
    # container for best solution found so far: [best_cost, best_order]
    best = [float('inf'), []]
    relics_left = set(relics)

    _explore(dist_table, spawn, relics_left, [], 0, exit_node, best)
    return tuple(best)


def _explore(dist_table, current_loc, relics_remaining, relics_visited_order,
             cost_so_far, exit_node, best):
    """
    Recursive helper for find_optimal_route.

    Parameters
    ----------
    dist_table : dict[node, dict[node, float]]
    current_loc : node
    relics_remaining : collection
        Your chosen data structure from README Part 5b.
    relics_visited_order : list[node]
    cost_so_far : float
    exit_node : node
    best : list
        Mutable container for the best solution found so far.

    Returns
    -------
    None
        Updates best in place.

    Implement: base case, pruning, recursive case, backtracking.

    REQUIRED: Add a 1-2 sentence comment near your pruning condition
    explaining why it is safe (cannot skip the optimal solution).
    This comment is graded.
    """
    # PRUNING CONDITION
    # This is safe to prune because edge weights are nonnegative so costs can only go up.
    # Checking here allows us to maintain the current cheapest solution, while preventing wasting time.
    if cost_so_far >= best[0]:
        return
    
    # base case
    if not relics_remaining:
        # check cost from last relic to exit
        exit_cost = dist_table[current_loc].get(exit_node, float('inf'))
        total_cost = cost_so_far + exit_cost

        if total_cost < best[0]:
            best[0] = total_cost
            best[1] = list(relics_visited_order) # copy list
        return

    # recursive case
    for next in list(relics_remaining):
        # use a list for safety
        travel_cost = dist_table[current_loc].get(next, float('inf'))
        
        # node is unreachable, skip
        if travel_cost == float('inf'):
            continue
        
        # modify state
        relics_remaining.remove(next)
        relics_visited_order.append(next)

        # recursively search
        _explore(dist_table, next, relics_remaining, relics_visited_order,
                 cost_so_far + travel_cost, exit_node, best)

        # backtrack
        relics_visited_order.pop()
        relics_remaining.add(next)


# =============================================================================
# PIPELINE
# =============================================================================

def solve(graph, spawn, relics, exit_node):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    tuple[float, list[node]]
        (minimum_fuel_cost, ordered_relic_list)
        Returns (float('inf'), []) if no valid route exists.

    TODO
    """
    dist_table = precompute_distances(graph, spawn, relics, exit_node)
    result  = find_optimal_route(dist_table, spawn, relics, exit_node)
    return result


# =============================================================================
# PROVIDED TESTS (do not modify)
# Graders will run additional tests beyond these.
# =============================================================================

def _run_tests():
    print("Running provided tests...")

    # Test 1: Spec illustration. Optimal cost = 4.
    graph_1 = {
        'S': [('B', 1), ('C', 2), ('D', 2)],
        'B': [('D', 1), ('T', 1)],
        'C': [('B', 1), ('T', 1)],
        'D': [('B', 1), ('C', 1)],
        'T': []
    }
    cost, order = solve(graph_1, 'S', ['B', 'C', 'D'], 'T')
    assert cost == 4, f"Test 1 FAILED: expected 4, got {cost}"
    print(f"  Test 1 passed  cost={cost}  order={order}")

    # Test 2: Single relic. Optimal cost = 5.
    graph_2 = {
        'S': [('R', 3)],
        'R': [('T', 2)],
        'T': []
    }
    cost, order = solve(graph_2, 'S', ['R'], 'T')
    assert cost == 5, f"Test 2 FAILED: expected 5, got {cost}"
    print(f"  Test 2 passed  cost={cost}  order={order}")

    # Test 3: No valid path to exit. Must return (inf, []).
    graph_3 = {
        'S': [('R', 1)],
        'R': [],
        'T': []
    }
    cost, order = solve(graph_3, 'S', ['R'], 'T')
    assert cost == float('inf'), f"Test 3 FAILED: expected inf, got {cost}"
    print(f"  Test 3 passed  cost={cost}")

    # Test 4: Relics reachable only through intermediate rooms.
    # Optimal cost = 6.
    graph_4 = {
        'S': [('X', 1)],
        'X': [('R1', 2), ('R2', 5)],
        'R1': [('Y', 1)],
        'Y': [('R2', 1)],
        'R2': [('T', 1)],
        'T': []
    }
    cost, order = solve(graph_4, 'S', ['R1', 'R2'], 'T')
    assert cost == 6, f"Test 4 FAILED: expected 6, got {cost}"
    print(f"  Test 4 passed  cost={cost}  order={order}")

    # Test 5: Explanation functions must return non-placeholder strings.
    for fn in [explain_problem, dijkstra_invariant_check, explain_search]:
        result = fn()
        assert isinstance(result, str) and result != "TODO" and len(result) > 20, \
            f"Test 5 FAILED: {fn.__name__} returned placeholder or empty string"
    print("  Test 5 passed  explanation functions are non-empty")

    print("\nAll provided tests passed.")


if __name__ == "__main__":
    _run_tests()
