
import pandas as pd
import matplotlib.pyplot as plt

# Load prediction history
data = pd.read_csv("student_predictions.csv")

# Calculate statistics
total = len(data)
passed = (data["Predicted_Result"] == "Pass").sum()
failed = (data["Predicted_Result"] == "Fail").sum()

percentage = (passed / total) * 100 if total > 0 else 0

# Display dashboard
print("====================================")
print("     STUDENT PERFORMANCE DASHBOARD")
print("====================================")

print("Total Students:", total)
print("Students Passed:", passed)
print("Students Failed:", failed)
print("Pass Percentage:", round(percentage, 2), "%")

# Create graph
plt.figure(figsize=(7, 5))

plt.bar(
    ["Pass", "Fail"],
    [passed, failed]
)

plt.title("Student Performance Dashboard")
plt.xlabel("Result")
plt.ylabel("Number of Students")

plt.show()
