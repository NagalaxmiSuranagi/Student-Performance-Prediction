
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("dataset.csv")

# Graph 1: Study Hours vs Previous Marks
plt.figure(figsize=(7, 5))
sns.scatterplot(
    data=data,
    x="Study_Hours",
    y="Previous_Marks",
    hue="Final_Result"
)
plt.title("Study Hours vs Previous Marks")
plt.show()

# Graph 2: Attendance vs Previous Marks
plt.figure(figsize=(7, 5))
sns.scatterplot(
    data=data,
    x="Attendance",
    y="Previous_Marks",
    hue="Final_Result"
)
plt.title("Attendance vs Previous Marks")
plt.show()

# Graph 3: Pass and Fail Count
plt.figure(figsize=(7, 5))
sns.countplot(data=data, x="Final_Result")
plt.title("Student Pass and Fail Count")
plt.show()
