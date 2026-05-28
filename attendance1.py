import csv

students = []
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    for row in reader:
        students.append({"Name": row[0], "Attendance": "Absent"})

print("=== Attendance System ===")
print("Enter student names (type 'done' when finished):\n")

while True:
    name = input("Enter name: ").strip()
    if name.lower() == "done":
        break
    found = False
    for student in students:
        if student["Name"].lower() == name.lower():
            student["Attendance"] = "Present"
            print(f"  ✓ {name} marked Present")
            found = True
    if not found:
        print(f"  ✗ {name} not found in list")

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Attendance"])
    for student in students:
        writer.writerow([student["Name"], student["Attendance"]])

print("\n=== Final Attendance ===")
for student in students:
    print(f"  {student['Name']} - {student['Attendance']}")
print("\nAttendance saved to students.csv!")