
import json

with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)

subjects = ["riyaziyyat", "fizika", "informatika"]

groups = {}
highest = {}

for subject in subjects:
    highest[subject] = {"bal": -1, "ad": ""}

for student in students:
    name = student["ad"]
    group = student["qrup"]

    scores = []

    for subject, score in student["ballar"].items():
        if isinstance(score, (int, float)) and not isinstance(score, bool):
            scores.append(score)

            if score > highest[subject]["bal"]:
                highest[subject]["bal"] = score
                highest[subject]["ad"] = name
        else:
            print(f"{name} — {subject}: bal düzgün deyil")

    if scores:
        average = sum(scores) / len(scores)
        groups.setdefault(group, []).append(average)

        if average >= 91:
            grade = "A"
        elif average >= 81:
            grade = "B"
        elif average >= 71:
            grade = "C"
        elif average >= 61:
            grade = "D"
        elif average >= 51:
            grade = "E"
        else:
            grade = "F"

        print(name, "Orta bal:", round(average, 2), "Qiymət:", grade)

print("\nFənlər üzrə ən yüksək ballar:")

for subject, data in highest.items():
    print(subject, data["bal"], data["ad"])

print("\nQrupların orta balları:")

for group, averages in groups.items():
    print(group, round(sum(averages) / len(averages), 2))
