def pair_sum(arr, target):          
    l, r = 0, len(arr) - 1
    while l < r:
        s = arr[l] + arr[r]
        if s == target:
            return arr[l], arr[r]
        if s < target:
            l += 1
        else:
            r -= 1
    return None
print(pair_sum([1, 3, 4, 6, 8, 11], 10))   # (4, 6)