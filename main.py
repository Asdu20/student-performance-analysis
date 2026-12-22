import pandas as pd
import matplotlib.pyplot as plt

# Read student data
df = pd.read_csv("students.csv")

# Calculate average marks
subjects = ["Python", "Maths", "English"]
df["Average"] = df[subjects].mean(axis=1).round(2)

# Calculate result
df["Result"] = df["Average"].apply(
    lambda marks: "Pass" if marks >= 40 else "Fail"
)

# Display report
print("\n===== STUDENT PERFORMANCE REPORT =====")
print(df.to_string(index=False))

print("\nClass Average:", round(df["Average"].mean(), 2))
print("Total Students:", len(df))
print("Passed:", (df["Result"] == "Pass").sum())
print("Failed:", (df["Result"] == "Fail").sum())

# Create chart
plt.figure(figsize=(10, 5))
plt.bar(df["Name"], df["Average"])
plt.title("Student Performance Analysis")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("performance_chart.png")
plt.show()

# Save analysed report
df.to_csv("analysis_report.csv", index=False)

print("\nReport saved as analysis_report.csv")
print("Chart saved as performance_chart.png")