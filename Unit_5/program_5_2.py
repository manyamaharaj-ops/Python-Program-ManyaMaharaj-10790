import pandas as pd
import matplotlib.pyplot as plt

# Create student data
data = {
    "Student": [
        "Aman", "Rahul", "Adarsh", "Rohit", "Priya",
        "Neha", "Vikas", "Anjali", "Sumit", "Pooja",
        "Karan", "Riya", "Mohit", "Sneha", "Arjun",
        "Nisha", "Varun", "Simran", "Aakash", "Kavya"
    ],
    "Maths": [78, 85, 90, 65, 88, 76, 70, 95, 82, 91,
              67, 89, 74, 93, 80, 72, 86, 77, 84, 96],
    "Science": [82, 79, 91, 70, 85, 80, 75, 92, 88, 94,
                69, 87, 78, 90, 83, 74, 89, 81, 86, 95],
    "English": [75, 88, 84, 72, 90, 79, 68, 94, 85, 89,
                71, 92, 76, 87, 82, 78, 91, 80, 83, 93],
    "Computer": [90, 86, 95, 68, 92, 84, 73, 98, 89, 96,
                 75, 91, 80, 94, 87, 79, 93, 85, 88, 97],
    "History": [70, 82, 88, 74, 86, 77, 72, 90, 80, 92,
                65, 85, 78, 89, 81, 76, 87, 79, 84, 94]
}

df = pd.DataFrame(data)

# Calculate total and average marks
subjects = ["Maths", "Science", "English", "Computer", "History"]

df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

# Calculate subject-wise average
subject_average = df[subjects].mean()

# Grade calculation
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    else:
        return "D"

df["Grade"] = df["Average"].apply(calculate_grade)

# Display student report
print("STUDENT PERFORMANCE REPORT")
print(df)

print("\nSubject-wise Average Marks:")
print(subject_average)

# Create three charts
plt.figure(figsize=(12, 10))

# Bar chart
plt.subplot(2, 2, 1)
subject_average.plot(kind="bar")
plt.title("Subject-wise Average Marks")
plt.ylabel("Average Marks")
plt.xticks(rotation=30)

# Pie chart
plt.subplot(2, 2, 2)
df["Grade"].value_counts().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Grade Distribution")
plt.ylabel("")

# Histogram
plt.subplot(2, 2, 3)
plt.hist(df["Total"], bins=6, edgecolor="black")
plt.title("Student Total Marks Distribution")
plt.xlabel("Total Marks")
plt.ylabel("Number of Students")

plt.tight_layout()

# Save chart
plt.savefig("student_performance.png", dpi=300)

plt.show()

# Save student report
df.to_csv("student_report.csv", index=False)

print("\nChart saved as student_performance.png")
print("Report saved as student_report.csv")
