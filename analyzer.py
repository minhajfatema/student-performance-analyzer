import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("students.csv")

# 2. Calculate Total Marks and Percentage
subjects = ["Maths", "Programming", "Physics", "Electronics"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = (df["Total"] / 400) * 100

# 3. Assign Grades based on Percentage
def assign_grade(pct):
    if pct >= 90:
        return "A+"
    elif pct >= 80:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 60:
        return "C"
    else:
        return "D"

df["Grade"] = df["Percentage"].apply(assign_grade)

# 4. Flag Low Attendance (< 75%)
df["Attendance_Status"] = df["Attendance_Pct"].apply(
    lambda x: "Shortage (<75%)" if x < 75 else "Eligible"
)

# 5. Print Summary Report to Terminal
print("=== 1ST SEMESTER PERFORMANCE REPORT ===")
print(df[["Roll_No", "Name", "Percentage", "Grade", "Attendance_Status"]])

print("\n=== SUBJECT AVERAGES ===")
print(df[subjects].mean().round(2))

topper = df.loc[df["Percentage"].idxmax()]
print(f"\nClass Topper: {topper['Name']} ({topper['Percentage']:.2f}%)")

# 6. Generate and Save Visualizations
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Chart 1: Student Overall Percentage
colors = ["#2ecc71" if status == "Eligible" else "#e74c3c" for status in df["Attendance_Status"]]
axes[0].bar(df["Name"], df["Percentage"], color=colors)
axes[0].set_title("Student Percentage (Red = Attendance < 75%)")
axes[0].set_ylabel("Percentage (%)")
axes[0].tick_params(axis="x", rotation=45)
axes[0].set_ylim(0, 105)

# Chart 2: Subject-Wise Class Average
subject_means = df[subjects].mean()
axes[1].bar(subjects, subject_means, color="#3498db")
axes[1].set_title("Subject-Wise Class Average")
axes[1].set_ylabel("Average Marks (out of 100)")
axes[1].set_ylim(0, 100)

plt.tight_layout()
plt.savefig("performance_chart.png", dpi=300)
print("\nChart saved successfully as 'performance_chart.png'!")
