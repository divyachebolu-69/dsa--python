import heapq
patients = []
heapq.heappush(patients, (3, "Fever"))
heapq.heappush(patients, (1, "Heart attack"))
heapq.heappush(patients, (2, "Fracture"))
while patients:
    priority, case = heapq.heappop(patients)
    print(priority, case)   