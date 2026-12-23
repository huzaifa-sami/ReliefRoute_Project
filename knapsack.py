from algorithms.sorting import calculate_urgency
def brute_force_knapsack(requests, capacity):
    best_urgency = 0
    best_selection = []

    n = len(requests)

    for mask in range(1 << n):
        total_weight = 0
        total_urgency = 0
        selected = []

        for i in range(n):
            if mask & (1 << i):
                request = requests[i]

                weight = int(request["weight_kg"])
                urgency = calculate_urgency(request)

                total_weight += weight
                total_urgency += urgency
                selected.append(request)

        if total_weight <= capacity and total_urgency > best_urgency:
            best_urgency = total_urgency
            best_selection = selected

    return best_selection, best_urgency
def greedy_knapsack(requests, capacity):
    sorted_requests = sorted(
        requests,
        key=lambda r: calculate_urgency(r) / int(r["weight_kg"]),
        reverse=True
    )

    selected = []
    total_weight = 0
    total_urgency = 0

    for request in sorted_requests:
        weight = int(request["weight_kg"])

        if total_weight + weight <= capacity:
            selected.append(request)
            total_weight += weight
            total_urgency += calculate_urgency(request)

    return selected, total_urgency
def dp_knapsack(requests, capacity):
    n = len(requests)

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = int(requests[i - 1]["weight_kg"])
        urgency = calculate_urgency(requests[i - 1])

        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]

            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    urgency + dp[i - 1][w - weight]
                )

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            request = requests[i - 1]
            selected.append(request)
            w -= int(request["weight_kg"])

    selected.reverse()

    return selected, dp[n][capacity]