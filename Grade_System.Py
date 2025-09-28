# Simple Grade System in Python

def get_grade_gpa(percentage):
    if percentage >= 0.90: return "A+", 4.0
    elif percentage >= 0.85: return "A", 3.5
    elif percentage >= 0.70: return "B", 2.5
    elif percentage >= 0.60: return "C", 2.0
    else: return "Fail", 0.0

n = int(input("Enter number of subjects: "))
data, total_gpa, total_credits = [], 0, 0

for i in range(n):
    sub = input("\nSubject Name: ")
    credit = int(input("Credit Hours: "))
    mid = int(input("Mid: "))
    ses = int(input("Sessional: "))
    final = int(input("Final: "))
    max_marks = int(input("Max Marks: "))
    
    total = mid + ses + final
    perc = total / max_marks
    grade, gpa = get_grade_gpa(perc)
    
    data.append([sub, credit, total, max_marks, round(perc,2), grade, gpa])
    total_gpa += gpa * credit
    total_credits += credit

print("\n===== Grade Report =====")
for d in data:
    print(f"{d[0]} | CH: {d[1]} | {d[2]}/{d[3]} | {d[4]*100:.1f}% | Grade: {d[5]} | GPA: {d[6]}")
print("\nOverall GPA:", round(total_gpa/total_credits, 2))