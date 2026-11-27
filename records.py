
import pandas as pd

data = pd.read_csv("student_predictions.csv")

print("\n===== STUDENT PERFORMANCE RECORDS =====")

print(data.to_string(index=False))

print("\n===== SEARCH STUDENT =====")

name = input("Enter student name to search: ")

result = data[
    data["Student_Name"].str.lower() == name.lower()
]

if not result.empty:
    print("\nStudent Found!")
    print(result.to_string(index=False))
else:
    print("\nStudent not found!")

print("\nTotal Records:", len(data))
