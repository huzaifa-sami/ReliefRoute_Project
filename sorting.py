
def calculate_urgency(request):
    return (
        int(request["severity"]) * int(request["people"])
        + 5 * int(request["hours_waiting"])
    )


def merge_sort(requests):
    if len(requests) <= 1:
        return requests

    middle = len(requests) // 2

    left = merge_sort(requests[:middle])
    right = merge_sort(requests[middle:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if calculate_urgency(left[i]) >= calculate_urgency(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

def quick_sort(requests):
    if len(requests) <= 1:
        return requests

    pivot = calculate_urgency(requests[-1])

    higher = []
    equal = []
    lower = []

    for request in requests:
        score = calculate_urgency(request)

        if score > pivot:
            higher.append(request)
        elif score == pivot:
            equal.append(request)
        else:
            lower.append(request)

    return quick_sort(higher) + equal + quick_sort(lower)
