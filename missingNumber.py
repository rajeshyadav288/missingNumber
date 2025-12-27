def missingNum(arr):
    n = len(arr)
    n = n + 1
    total_sum = (n * (n + 1)) // 2

    Sum = 0
    for i in range(len(arr)):
        Sum += arr[i]

    return total_sum - Sum


arr = list(map(int, input().split()))
print(missingNum(arr))
