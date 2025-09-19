Student_data = {
    "st-1": {"Maths": 85, "Urdu": 70, "Sindhi": 40, "Chemistry": 90, "Physics": 60},
    "st-2": {"Maths": 70, "Urdu": 75, "Sindhi": 40, "Chemistry": 90, "Physics": 60},
    "st-3": {"Maths": 80, "Urdu": 70, "Sindhi": 95, "Chemistry": 90, "Physics": 60},
    "st-4": {"Maths": 80, "Urdu": 70, "Sindhi": 50, "Chemistry": 85, "Physics": 60},
    "st-5": {"Maths": 80, "Urdu": 75, "Sindhi": 40, "Chemistry": 90, "Physics": 60},
}

# 1. Max and Min marks in every subject with StudentID
subjects = list(next(iter(Student_data.values())).keys())
for subject in subjects:
    max_st = max(Student_data.items(), key=lambda x: x[1][subject])
    min_st = min(Student_data.items(), key=lambda x: x[1][subject])
    print(f"{subject} -> Max: {max_st[0]}={max_st[1][subject]}, Min: {min_st[0]}={min_st[1][subject]}")

print()

# 2. Max and Min marks of every student with subject name
for st, marks in Student_data.items():
    max_sub = max(marks.items(), key=lambda x: x[1])
    min_sub = min(marks.items(), key=lambda x: x[1])
    print(f"{st} -> Max: {max_sub[0]}={max_sub[1]}, Min: {min_sub[0]}={min_sub[1]}")

print()

# 3. Rank students on their total marks
totals = {st: sum(marks.values()) for st, marks in Student_data.items()}
ranked = sorted(totals.items(), key=lambda x: x[1], reverse=True)
for rank, (st, total) in enumerate(ranked, 1):
    print(f"Rank {rank}: {st} with {total}")
