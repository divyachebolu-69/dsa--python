def max_water(heights):
    l, r = 0, len(heights) - 1
    best = 0
    while l < r:
        area = min(heights[l], heights[r]) * (r - l)
        best = max(best, area)
        if heights[l] < heights[r]:           
            l += 1
        else:
            r -= 1
    return best
print(max_water([1, 8, 6, 2, 5, 4, 8, 3, 7]))