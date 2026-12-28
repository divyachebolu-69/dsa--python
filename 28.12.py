students = [("Ravi", 72), ("Sita", 91), ("Anil", 85)]
students.sort(key=lambda s: s[1], reverse=True)
print(students)   # [('Sita', 91), ('Anil', 85), ('Ravi', 72)]