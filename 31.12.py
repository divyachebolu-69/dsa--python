def rotate_array(nums, k):
    k = k % len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]
