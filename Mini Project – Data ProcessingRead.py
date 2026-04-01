import csv
import json

student_list = []

try:
    with open("student_list.csv") as f:
        for row in csv.DictReader(f):
            row["score"] = int(row["score"])
            student_list.append(row)
except:
    print("student_list.csv not found")
    exit()

for s in student_list:
    if s["score"] >= 90:
        s["result_grade"] = "A"
    elif s["score"] >= 75:
        s["result_grade"] = "B"
    else:
        s["result_grade"] = "C"

while True:
    print("\n1.View 2.Topper 3.Avg 4.Save 5.Exit")
    choice = input("Choice: ")

    if choice == "1":
        print(student_list)

    elif choice == "2":
        topper = max(student_list, key=lambda x: x["score"])
        print("Topper:", topper["name"], topper["score"])

    elif choice == "3":
        average = sum(s["score"] for s in student_list) / len(student_list)
        print("Average:", round(average, 2))

    elif choice == "4":
        with open("output.json", "w") as f:
            json.dump(student_list, f, indent=4)
        print("Saved")

    elif choice == "5":
        break

    else:
        print("Invalid")
