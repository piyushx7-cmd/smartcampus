def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


def search_and_sort():

    ids = [105, 102, 110, 108, 101, 115]

    print("\\n=== Sorting and Searching ===")

    print("Original IDs:", ids)

    sorted_ids = bubble_sort(ids)

    print("Sorted IDs:", sorted_ids)

    target = int(input("Enter ID to search: "))

    linear_result = linear_search(sorted_ids, target)

    binary_result = binary_search(sorted_ids, target)

    print("Linear Search Result:", linear_result)

    print("Binary Search Result:", binary_result)