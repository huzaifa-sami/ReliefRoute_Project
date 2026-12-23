
from algorithms.graph import dijkstra


def exact_tour(graph, start, destinations):
    # Identify reachable and unreachable camps
    distances, _ = dijkstra(graph, start)

    reachable = [
        camp for camp in destinations
        if distances.get(camp, float("inf")) != float("inf")
    ]

    unreachable = [
        camp for camp in destinations
        if distances.get(camp, float("inf")) == float("inf")
    ]

    if not reachable:
        return [start, start], 0, unreachable

    n = len(reachable)

    # Precompute shortest distances
    locations = [start] + reachable
    distance_map = {}

    for location in locations:
        distances, _ = dijkstra(graph, location)

        for target in locations:
            distance_map[(location, target)] = distances.get(
                target, float("inf")
            )

    dp = {}

    # Initial states
    for i, destination in enumerate(reachable):
        dp[(1 << i, i)] = (
            distance_map[(start, destination)],
            None
        )

    # Held-Karp Dynamic Programming
    for mask in range(1, 1 << n):
        for last in range(n):
            state = (mask, last)

            if state not in dp:
                continue

            current_distance = dp[state][0]

            for nxt in range(n):
                if mask & (1 << nxt):
                    continue

                distance = distance_map[
                    (reachable[last], reachable[nxt])
                ]

                if distance == float("inf"):
                    continue

                new_mask = mask | (1 << nxt)
                new_distance = current_distance + distance
                new_state = (new_mask, nxt)

                if (
                    new_state not in dp
                    or new_distance < dp[new_state][0]
                ):
                    dp[new_state] = (new_distance, last)

    # Find best return route
    full_mask = (1 << n) - 1
    best_distance = float("inf")
    best_last = None

    for last in range(n):
        state = (full_mask, last)

        if state not in dp:
            continue

        return_distance = distance_map[
            (reachable[last], start)
        ]

        total = dp[state][0] + return_distance

        if total < best_distance:
            best_distance = total
            best_last = last

    if best_last is None:
        return [start], float("inf"), unreachable

    # Reconstruct route
    route = []
    mask = full_mask
    last = best_last

    while last is not None:
        route.append(reachable[last])
        previous = dp[(mask, last)][1]
        mask ^= (1 << last)
        last = previous

    route.reverse()
    route = [start] + route + [start]

    return route, best_distance, unreachable


def nearest_neighbour_tour(graph, start, destinations):
    distances, _ = dijkstra(graph, start)

    unvisited = {
        camp for camp in destinations
        if distances.get(camp, float("inf")) != float("inf")
    }

    unreachable = sorted(
        camp for camp in destinations
        if distances.get(camp, float("inf")) == float("inf")
    )

    route = [start]
    current = start
    total_distance = 0

    while unvisited:
        distances, _ = dijkstra(graph, current)

        reachable = [
            camp for camp in unvisited
            if distances.get(camp, float("inf")) != float("inf")
        ]

        if not reachable:
            break

        next_camp = min(
            reachable,
            key=lambda camp: distances[camp]
        )

        total_distance += distances[next_camp]
        route.append(next_camp)
        unvisited.remove(next_camp)
        current = next_camp

    distances, _ = dijkstra(graph, current)
    return_distance = distances.get(start, float("inf"))

    if return_distance == float("inf"):
        return route, float("inf"), unreachable

    total_distance += return_distance
    route.append(start)

    return route, total_distance, unreachable


def shortest_distance(graph, start, target):
    distances, _ = dijkstra(graph, start)
    return distances.get(target, float("inf"))
