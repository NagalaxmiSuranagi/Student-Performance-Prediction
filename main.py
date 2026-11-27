
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("dataset.csv")

# Select input and output
X = data[['Study_Hours', 'Attendance',
          'Previous_Marks', 'Assignments',
          'Internal_Marks']]

y = data['Final_Result']

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

print("======================================")
print(" STUDENT PERFORMANCE PREDICTION SYSTEM")
print("======================================")

# Get student details
name = input("Enter Student Name: ")

study_hours = float(input("Enter Study Hours per Day: "))
attendance = float(input("Enter Attendance Percentage: "))
previous_marks = float(input("Enter Previous Marks: "))
assignments = float(input("Enter Assignment Marks: "))
internal_marks = float(input("Enter Internal Marks: "))

# Prepare student data
student = pd.DataFrame([[
    study_hours,
    attendance,
    previous_marks,
    assignments,
    internal_marks
]], columns=X.columns)

# Predict result
prediction = model.predict(student)

print("\n======================================")
print("STUDENT NAME:", name)
print("PREDICTED RESULT:", prediction[0])
print("======================================")

if prediction[0] == "Pass":
    print("Good! Keep up your performance.")
else:
    print("Attention! More academic support is needed.")
