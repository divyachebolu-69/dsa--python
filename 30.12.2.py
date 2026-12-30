def longest_unique_substring(s):
    seen = {}                             
    start = best = 0
    for i, ch in enumerate(s):
        if ch in seen and seen[ch] >= start:
            start = seen[ch] + 1         
        seen[ch] = i
        best = max(best, i - start + 1)
    return best
print(longest_unique_substring("abcabcbb"))