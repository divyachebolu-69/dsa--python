def daily_temperatures(temps):
    answer = [0] * len(temps)
    stack = [] 
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            prev = stack.pop()
            answer[prev] = i - prev
        stack.append(i)
    return answer
print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))