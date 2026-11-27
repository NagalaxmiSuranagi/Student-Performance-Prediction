
import tkinter as tk
import os
from tkinter import messagebox
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("dataset.csv")

X = data[['Study_Hours', 'Attendance',
          'Previous_Marks', 'Assignments',
          'Internal_Marks']]

y = data['Final_Result']

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Create window
root = tk.Tk()
root.title("Student Performance Prediction System")
root.geometry("500x600")
root.configure(bg="#EAF2F8")

# Heading
heading = tk.Label(
    root,
    text="STUDENT PERFORMANCE PREDICTION",
    font=("Arial", 16, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
heading.pack(pady=20)

# Input fields
fields = [
    "Student Name",
    "Study Hours",
    "Attendance",
    "Previous Marks",
    "Assignments",
    "Internal Marks"
]

entries = {}

for field in fields:
    label = tk.Label(
        root, text=field,
        font=("Arial", 11),
        bg="#EAF2F8"
    )
    label.pack(pady=5)

    entry = tk.Entry(root, font=("Arial", 11))
    entry.pack(pady=5)

    entries[field] = entry

# Prediction function
def predict_result():
    try:
        name = entries["Student Name"].get()

        if not name.strip():
            messagebox.showerror("Error", "Enter student name")
            return

        values = [
            float(entries["Study Hours"].get()),
            float(entries["Attendance"].get()),
            float(entries["Previous Marks"].get()),
            float(entries["Assignments"].get()),
            float(entries["Internal Marks"].get())
        ]

        if not (0 <= values[0] <= 24 and
                all(0 <= v <= 100 for v in values[1:])):
            messagebox.showerror(
                "Error", "Please enter valid values"
            )
            return

        student = pd.DataFrame(
            [values], columns=X.columns
        )

        result = model.predict(student)[0]
        # Save student prediction
        record = pd.DataFrame([{
            "Student_Name": name,
            "Study_Hours": values[0],
            "Attendance": values[1],
            "Previous_Marks": values[2],
            "Assignments": values[3],
            "Internal_Marks": values[4],
            "Predicted_Result": result
        }])

        file_name = "student_predictions.csv"

        record.to_csv(
            file_name,
            mode="a",
            header=not os.path.exists(file_name),
            index=False
        )

        messagebox.showinfo(
            "Prediction Result",
            f"Student Name: {name}\n"
            f"Predicted Result: {result}"
        )

    except ValueError:
        messagebox.showerror(
            "Error", "Please enter numbers in all fields"
        )

# Predict button
button = tk.Button(
    root,
    text="PREDICT RESULT",
    font=("Arial", 13, "bold"),
    bg="#2874A6",
    fg="white",
    command=predict_result
)
button.pack(pady=25)

# Run application
root.mainloop()

