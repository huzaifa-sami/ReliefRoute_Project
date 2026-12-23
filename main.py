
import csv
from pathlib import Path

from algorithms.sorting import (
    merge_sort,
    quick_sort,
    calculate_urgency
)

from algorithms.knapsack import (
    brute_force_knapsack,
    greedy_knapsack,
    dp_knapsack
)

from algorithms.graph import (
    build_graph,
    dijkstra,
    reconstruct_path,
    dijkstra_heap
)

from algorithms.tour import (
    exact_tour,
    nearest_neighbour_tour
)


# Project settings
DATA_DIR = Path("data")
DEPOT = "D0"
TRUCK_CAPACITY = 1000
FUEL_RANGE = 350


# Load CSV files
def load_csv(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


# Display selected relief requests
def print_selected_requests(selected):
    for request in selected:
        print(
            request["request_id"],
            "| Camp:", request["camp_id"],
            "| Item:", request["item"],
            "| Weight:", request["weight_kg"], "kg",
            "| Urgency:", calculate_urgency(request)
        )


# Display knapsack results
def show_knapsack_result(title, selected, total_urgency):
    total_weight = sum(
        int(request["weight_kg"]) for request in selected
    )

    print(f"\n===== {title} =====")
    print("Truck Capacity:", TRUCK_CAPACITY, "kg")
    print("Selected Requests:", len(selected))
    print("Total Weight:", total_weight, "kg")
    print("Total Urgency:", total_urgency)

    print_selected_requests(selected)


def main():

    print("===== RELIEF ROUTE PROJECT =====")

    # Load datasets
    locations = load_csv("locations.csv")
    roads = load_csv("roads.csv")
    requests = load_csv("requests.csv")

    print("\nDataset loaded successfully!")
    print("Total locations:", len(locations))
    print("Total roads:", len(roads))
    print("Total relief requests:", len(requests))

    flooded_roads = [
        road for road in roads
        if road["status"].lower() == "flooded"
    ]

    print("Flooded roads:", len(flooded_roads))

    # ==================================
    # MERGE SORT
    # ==================================

    print("\n===== MERGE SORT RESULTS =====")

    sorted_requests = merge_sort(requests)

    for request in sorted_requests[:10]:
        print(
            "Request:", request["request_id"],
            "| Camp:", request["camp_id"],
            "| Urgency:", calculate_urgency(request)
        )

    print("Merge Sort completed successfully!")

    # ==================================
    # QUICK SORT
    # ==================================

    print("\n===== QUICK SORT RESULTS =====")

    quick_sorted_requests = quick_sort(requests)

    for request in quick_sorted_requests[:10]:
        print(
            "Request:", request["request_id"],
            "| Camp:", request["camp_id"],
            "| Urgency:", calculate_urgency(request)
        )

    print("Quick Sort completed successfully!")

    # ==================================
    # KNAPSACK ALGORITHMS
    # ==================================

    # Brute Force uses a smaller dataset because
    # its running time grows exponentially.

    small_requests = requests[:15]

    print("\n===== BRUTE FORCE KNAPSACK =====")

    bf_selected, bf_urgency = brute_force_knapsack(
        small_requests,
        TRUCK_CAPACITY
    )

    show_knapsack_result(
        "BRUTE FORCE KNAPSACK",
        bf_selected,
        bf_urgency
    )

    print("\nBrute Force completed successfully!")

    # Greedy Knapsack

    greedy_selected, greedy_urgency = greedy_knapsack(
        requests,
        TRUCK_CAPACITY
    )

    show_knapsack_result(
        "GREEDY KNAPSACK",
        greedy_selected,
        greedy_urgency
    )

    print("\nGreedy Knapsack completed successfully!")

    # Dynamic Programming Knapsack

    dp_selected, dp_urgency = dp_knapsack(
        requests,
        TRUCK_CAPACITY
    )

    show_knapsack_result(
        "DP KNAPSACK",
        dp_selected,
        dp_urgency
    )

    print("\nDP Knapsack completed successfully!")

    # Get unique camps from selected requests

    selected_camps = sorted(set(
        request["camp_id"] for request in dp_selected
    ))

    print("\nCamps selected by DP Knapsack:", selected_camps)

    # ==================================
    # BUILD GRAPH
    # ==================================

    graph = build_graph(locations, roads)

    print("\n===== GRAPH INFORMATION =====")

    print("Flooded roads excluded:", len(flooded_roads))

    open_roads = sum(
        len(neighbours) for neighbours in graph.values()
    ) // 2

    print("Open roads in graph:", open_roads)

    # ==================================
    # DIJKSTRA
    # ==================================

    print("\n===== DIJKSTRA SHORTEST PATH =====")

    distances, previous = dijkstra(graph, DEPOT)

    print("\nShortest distances from Main Depot:")

    for camp in sorted(graph):

        distance = distances[camp]

        if distance == float("inf"):
            print(camp, ": No open route available")
        else:
            print(camp, ":", round(distance, 2), "km")

    print("\nActual Shortest Paths:")

    for camp in sorted(graph):

        if distances[camp] == float("inf"):
            print(camp, ": No route available")
        else:
            path = reconstruct_path(previous, camp)
            print(camp, ":", " -> ".join(path))

    print("\nDijkstra completed successfully!")

    # ==================================
    # BINARY HEAP DIJKSTRA
    # ==================================

    print("\n===== DIJKSTRA WITH BINARY HEAP =====")

    heap_distances, heap_previous = dijkstra_heap(
        graph,
        DEPOT
    )

    print("\nShortest distances using Binary Heap:")

    for camp in sorted(graph):

        distance = heap_distances[camp]

        if distance == float("inf"):
            print(camp, ": No open route available")
        else:
            print(camp, ":", round(distance, 2), "km")

    print("\nComparing both Dijkstra algorithms:")

    if distances == heap_distances:
        print("SUCCESS: Both algorithms produced identical distances!")
    else:
        print("ERROR: Dijkstra distances do not match!")

    print("Binary Heap Dijkstra completed successfully!")

    # ==================================
    # EXACT TOUR ORDERING
    # ==================================

    print("\n===== EXACT TOUR ORDERING =====")

    tour, total_distance, unreachable = exact_tour(
        graph,
        DEPOT,
        selected_camps
    )

    print("Selected Camps:", selected_camps)
    print("Optimal Tour:", " -> ".join(tour))
    print("Total Tour Distance:", round(total_distance, 2), "km")
    print("Unreachable Camps:", unreachable)

    print("\nExact Tour completed successfully!")

    # ==================================
    # FUEL VALIDATION
    # ==================================

    print("\n===== FUEL RANGE VALIDATION =====")

    print("Maximum Fuel Range:", FUEL_RANGE, "km")
    print("Required Tour Distance:", round(total_distance, 2), "km")

    if total_distance <= FUEL_RANGE:
        print("SUCCESS: Tour is within the fuel range.")
    else:
        print("WARNING: Tour exceeds the fuel range!")

    # ==================================
    # NEAREST NEIGHBOUR
    # ==================================

    print("\n===== NEAREST NEIGHBOUR HEURISTIC =====")

    (
        heuristic_tour,
        heuristic_distance,
        heuristic_unreachable
    ) = nearest_neighbour_tour(
        graph,
        DEPOT,
        selected_camps
    )

    print("Heuristic Tour:", " -> ".join(heuristic_tour))
    print("Heuristic Distance:", round(heuristic_distance, 2), "km")
    print("Unreachable Camps:", heuristic_unreachable)

    # ==================================
    # TOUR COMPARISON
    # ==================================

    print("\n===== TOUR COMPARISON =====")

    print("Exact Tour Distance:", round(total_distance, 2), "km")
    print("Heuristic Distance:", round(heuristic_distance, 2), "km")

    if heuristic_distance < total_distance:
        print("Heuristic found a shorter route.")

    elif heuristic_distance == total_distance:
        print("Both algorithms produced an equally good route.")

    else:
        difference = heuristic_distance - total_distance

        print("Extra Distance:", round(difference, 2), "km")

    print("\nNearest Neighbour completed successfully!")

    # ==================================
    # FINAL STATUS
    # ==================================

    print("\n===================================")
    print("RELIEF ROUTE PROJECT COMPLETED")
    print("===================================")


if __name__ == "__main__":
    main()
