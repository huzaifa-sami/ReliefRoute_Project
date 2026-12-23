
import csv
import time
from pathlib import Path

from algorithms.sorting import merge_sort, quick_sort
from algorithms.knapsack import (
    brute_force_knapsack,
    greedy_knapsack,
    dp_knapsack
)
from algorithms.graph import build_graph, dijkstra, dijkstra_heap
from algorithms.tour import exact_tour, nearest_neighbour_tour


DATA_DIR = Path("data")
RESULTS_DIR = Path("results")


def load_csv(filename):
    with open(DATA_DIR / filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def measure_time(function, *args):
    start = time.perf_counter()
    result = function(*args)
    elapsed = time.perf_counter() - start
    return result, elapsed


def main():
    RESULTS_DIR.mkdir(exist_ok=True)

    locations = load_csv("locations.csv")
    roads = load_csv("roads.csv")
    requests = load_csv("requests.csv")

    results = []

    # Sorting experiments
    for name, algorithm in [
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort)
    ]:
        _, elapsed = measure_time(algorithm, requests)
        results.append({
            "Algorithm": name,
            "Runtime_Seconds": elapsed
        })

    # Knapsack experiments
    small_requests = requests[:15]

    for name, algorithm, data in [
        ("Brute Force Knapsack", brute_force_knapsack, small_requests),
        ("Greedy Knapsack", greedy_knapsack, requests),
        ("DP Knapsack", dp_knapsack, requests)
    ]:
        _, elapsed = measure_time(algorithm, data, 1000)

        results.append({
            "Algorithm": name,
            "Runtime_Seconds": elapsed
        })

    # Dijkstra experiments
    graph = build_graph(locations, roads)

    for name, algorithm in [
        ("Linear Dijkstra", dijkstra),
        ("Binary Heap Dijkstra", dijkstra_heap)
    ]:
        _, elapsed = measure_time(algorithm, graph, "D0")

        results.append({
            "Algorithm": name,
            "Runtime_Seconds": elapsed
        })

    # Tour experiments
    _, exact_time = measure_time(
        exact_tour,
        graph,
        "D0",
        sorted(graph.keys() - {"D0"})
    )

    _, heuristic_time = measure_time(
        nearest_neighbour_tour,
        graph,
        "D0",
        sorted(graph.keys() - {"D0"})
    )

    results.append({
        "Algorithm": "Exact Tour",
        "Runtime_Seconds": exact_time
    })

    results.append({
        "Algorithm": "Nearest Neighbour Tour",
        "Runtime_Seconds": heuristic_time
    })

    output_file = RESULTS_DIR / "experiment_results.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Algorithm", "Runtime_Seconds"]
        )
        writer.writeheader()
        writer.writerows(results)

    print("\n===== EXPERIMENT RESULTS =====")

    for result in results:
        print(
            result["Algorithm"],
            ":",
            round(result["Runtime_Seconds"], 6),
            "seconds"
        )

    print("\nResults saved to:", output_file)


if __name__ == "__main__":
    main()
