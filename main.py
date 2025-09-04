import sys

def _merge_sort(arr, temp_arr, left, right):
    inv_count = 0
    if left < right:
        mid = (left + right) // 2
        inv_count += _merge_sort(arr, temp_arr, left, mid)
        inv_count += _merge_sort(arr, temp_arr, mid + 1, right)
        inv_count += merge(arr, temp_arr, left, mid, right)
    return inv_count

def merge(arr, temp_arr, left, mid, right):
    i = left
    j = mid + 1
    k = left
    inv_count = 0

    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp_arr[k] = arr[i]
            i += 1
            k += 1
        else:
            temp_arr[k] = arr[j]
            inv_count += (mid - i + 1)
            j += 1
            k += 1

    while i <= mid:
        temp_arr[k] = arr[i]
        i += 1
        k += 1

    while j <= right:
        temp_arr[k] = arr[j]
        j += 1
        k += 1

    for i in range(left, right + 1):
        arr[i] = temp_arr[i]

    return inv_count

def count_inversions(arr):
    n = len(arr)
    if n < 2:
        return 0
    temp_arr = [0] * n
    return _merge_sort(arr, temp_arr, 0, n - 1)

def main():
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            n = int(line.strip())
            if n == 0:
                break

            arr = []
            for _ in range(n):
                arr.append(int(sys.stdin.readline().strip()))

            print(count_inversions(arr))
        except (IOError, ValueError):
            break

if __name__ == "__main__":
    main()
