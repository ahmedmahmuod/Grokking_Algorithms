def binary_search(arr, search_item):
    low = 0
    high = len(arr) - 1
    counter = 0

    while low <= high:
        counter += 1

        mid = (low + high) // 2

        if search_item == arr[mid]:
            return f"Found {arr[mid]} in {counter} movements"
        elif search_item > arr[mid]:
            low = mid + 1
        else:
            high = mid - 1

    return f"Not found after {counter} movements!"


data_base = list(range(1, 1_000_001))

print(binary_search(data_base, 250000))
