import sys

def merge_count(arr, temp, left, right):
    if left >= right:
        return 0
    mid = (left + right) // 2
    inv = merge_count(arr, temp, left, mid)
    inv += merge_count(arr, temp, mid+1, right)
    inv += merge(arr, temp, left, mid, right)
    return inv

def merge(arr, temp, left, mid, right):
    i, j, k = left, mid+1, left
    inv_count = 0
    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp[k] = arr[i]
            i += 1
        else:
            temp[k] = arr[j]
            inv_count += (mid - i + 1)
            j += 1
        k += 1
    while i <= mid:
        temp[k] = arr[i]
        i += 1
        k += 1
    while j <= right:
        temp[k] = arr[j]
        j += 1
        k += 1
    for i in range(left, right+1):
        arr[i] = temp[i]
    return inv_count

def solve():
    input_data = sys.stdin.read().strip().split()
    idx = 0
    while True:
        n = int(input_data[idx]); idx += 1
        if n == 0:
            break
        arr = [int(input_data[idx+i]) for i in range(n)]
        idx += n
        temp = [0]*n
        print(merge_count(arr, temp, 0, n-1))

if __name__ == "__main__":
    solve()
