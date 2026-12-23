
def build_graph(locations, roads):
    graph = {loc["location_id"]: [] for loc in locations}

    for road in roads:
        if road["status"].lower() == "flooded":
            continue

        source = road["from_id"]
        destination = road["to_id"]
        distance = float(road["distance_km"])

        if distance <= 0:
            raise ValueError("Road distance must be positive")

        graph[source].append((destination, distance))
        graph[destination].append((source, distance))

    return graph


def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    unvisited = set(graph)

    distances[start] = 0

    while unvisited:
        current = min(
            unvisited,
            key=lambda node: distances[node]
        )

        if distances[current] == float("inf"):
            break

        unvisited.remove(current)

        for neighbor, weight in graph[current]:
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

    return distances, previous
def reconstruct_path(previous, target):
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path
import heapq


def dijkstra_heap(graph, start):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current = heapq.heappop(priority_queue)

        if current_distance > distances[current]:
            continue

        for neighbor, weight in graph[current]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances, previous