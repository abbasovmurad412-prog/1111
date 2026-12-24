
import json

with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)

report = []

for student in students:
    scores = []

    for score in student["ballar"].values():
        if isinstance(score, (int, float)) and not isinstance(score, bool):
            scores.append(score)

    if not scores:
        continue

    average = sum(scores) / len(scores)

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

    status = "keçdi" if average >= 51 else "kəsildi"

    report.append({
        "ad": student["ad"],
        "orta_bal": round(average, 2),
        "qiymət": grade,
        "status": status
    })

report.sort(key=lambda x: x["orta_bal"], reverse=True)

with open("report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, ensure_ascii=False, indent=2)

with open("report.json", "r", encoding="utf-8") as file:
    data = json.load(file)

passed = sum(1 for student in data if student["status"] == "keçdi")

print(f"Hesabatda {len(data)} tələbə var, {passed}-ü keçdi")