def binary_search(arr, key):
    l, r = 0, len(arr) - 1
    while l <= r:
        mid = (l + r) // 2
        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            r = mid - 1
        else:
            l = mid + 1
    return -1
