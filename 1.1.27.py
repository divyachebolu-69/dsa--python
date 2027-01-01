def subarray_sum(nums, k):
    count = 0
    running = 0
    seen = {0: 1}
    for n in nums:
        running += n
        count += seen.get(running - k, 0)
        seen[running] = seen.get(running, 0) + 1
    return count
print(subarray_sum([1, 2, 1, 2, 1], 3))