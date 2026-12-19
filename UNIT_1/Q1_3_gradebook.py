# Name: Archana choure
# Roll No: RU-25-10267
# Unit: 1
# Question: 1.3

# ---------- INPUT: nested tuple of tuples ----------
n = int(input("Enter number of students: "))

students = ()   # empty tuple, hum isme naye tuples jodte jayenge
for i in range(n):
    print(f"\n--- Student {i + 1} ---")
    roll_no = int(input("Roll No: "))
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): ")) for j in range(4))
    students += ((roll_no, name, marks),)   # (roll_no, name, (m1, m2, m3, m4))

# ---------- GRADE FUNCTION ----------
def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

# ---------- COMPUTE RESULTS (tuple unpacking) ----------
results = ()
for roll_no, name, (m1, m2, m3, m4) in students:    # unpacking
    total = m1 + m2 + m3 + m4
    percentage = total / 4
    grade = get_grade(percentage)
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results += ((roll_no, name, total, percentage, grade, passed_all),)

# ---------- DISPLAY TABLE ----------
print("\n" + "=" * 62)
print(f"{'Roll':<6}{'Name':<15}{'Total':>8}{'Percent':>10}{'Grade':>8}{'Status':>10}")
print("=" * 62)
for roll_no, name, total, percentage, grade, passed_all in results:
    status = "Pass" if passed_all else "Fail"
    print(f"{roll_no:<6}{name:<15}{total:>8.1f}{percentage:>9.2f}%{grade:>8}{status:>10}")
print("=" * 62)

# ---------- TOPPER & LOWEST ----------
topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass Topper  : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest Scorer : {lowest[1]} ({lowest[3]:.2f}%)")

# ---------- SUBJECT-WISE AVERAGES ----------
print("\nSubject-wise Averages:")
for j in range(4):
    subject_total = 0
    for student in students:
        subject_total += student[2][j]       # student[2] = marks tuple
    print(f"  Subject {j + 1}: {subject_total / n:.2f}")

# ---------- PASSING ALL SUBJECTS ----------
pass_count = sum(1 for r in results if r[5])
print(f"\nStudents who passed all subjects: {pass_count} out of {n}")

# ---------- RANKED TUPLE OF NAMES ----------
ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("\nRank List (by percentage):")
for rank, name in enumerate(ranked, start=1):
    print(f"  {rank}. {name}")
print("\nRanked tuple:", ranked)