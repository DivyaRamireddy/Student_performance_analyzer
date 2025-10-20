# 📊 Student Performance Analyzer (Advanced)
# Author: Divya Reddy

import pandas as pd
import matplotlib.pyplot as plt

# Read data from CSV (you can create 'students.csv' manually or dynamically)
data = {
    'Name': ['Riya', 'Aarav', 'Sneha', 'Kiran', 'Divya', 'Manoj', 'Tara', 'Vikram'],
    'Maths': [85, 92, 76, 88, 95, 67, 80, 91],
    'Science': [90, 87, 89, 93, 91, 70, 83, 94],
    'English': [78, 85, 82, 80, 88, 65, 75, 90]
}

df = pd.DataFrame(data)

# Save to CSV (for practice)
df.to_csv("students.csv", index=False)

# Read back the data
df = pd.read_csv("students.csv")
print("=== 🎓 Student Performance Data ===")
print(df, "\n")

# 🧮 Add Average and Grade
df["Average"] = df[['Maths', 'Science', 'English']].mean(axis=1)

def assign_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "F"

df["Grade"] = df["Average"].apply(assign_grade)
print("📘 Grades Assigned:")
print(df, "\n")

# 🏆 Top Performers
top_overall = df.loc[df["Average"].idxmax()]
print(f"🏅 Top Overall Performer: {top_overall['Name']} ({top_overall['Average']:.2f})\n")

# 📈 Top scorers by subject
print("🌟 Top Scorers by Subject:")
for subject in ['Maths', 'Science', 'English']:
    topper = df.loc[df[subject].idxmax()]
    print(f"➡️ {subject}: {topper['Name']} ({topper[subject]})")
print()

# 📊 Class Averages (subject-wise)
subject_avg = df[['Maths', 'Science', 'English']].mean()
print("📉 Subject-wise Class Average:")
print(subject_avg, "\n")

# 🧩 Sort students by average
df_sorted = df.sort_values(by="Average", ascending=False)
print("📚 Students Sorted by Average:")
print(df_sorted[["Name", "Average", "Grade"]], "\n")

# 📊 Visualization - Subject averages
subject_avg.plot(kind='bar', color=['skyblue', 'lightgreen', 'lightcoral'])
plt.title("📊 Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()

# 💾 Save processed data
df_sorted.to_csv("student_report.csv", index=False)
print("✅ Detailed report saved to 'student_report.csv'")
