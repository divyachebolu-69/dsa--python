def permutations(nums):
    result = []
    def pick(path, remaining):
        if len(remaining) == 0:
            result.append(path)
            return
        for i in range(len(remaining)):
            chosen = remaining[i]
            others = remaining[:i] + remaining[i + 1:]  
            pick(path + [chosen], others)
    pick([], nums)
    return result
print(permutations([1, 2, 3]))