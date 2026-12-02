import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

raw_data = {
    "StudentID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11],
    "Gender": ["Female", "Male", "Female", "Male", "Female", "Male", "Female", "Male", "Female", "Male", "Female", "Female"],
    "StudyHours": [4.5, 3.0, 6.0, 2.5, 5.0, 3.5, 5.5, 4.0, 6.5, 2.0, 4.0, 4.0],
    "Attendance(%)": [90, 82, 95, 78, 88, 85, 92, 86, 94, 75, 84, 84],
    "Marks": [78.0, 70.0, 88.0, np.nan, 80.0, 74.0, 84.0, 76.0, 91.0, 65.0, np.nan, np.nan]
}

raw_data["Marks"][11] = raw_data["Marks"][10]
pd.DataFrame(raw_data).to_csv("student_performance.csv", index=False)

df = pd.read_csv("student_performance.csv")
print("Shape:", df.shape)
print(df.info())

print("Missing values per column:")
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

df_clean = df.drop_duplicates().copy()
df_clean["Marks"] = df_clean["Marks"].fillna(df_clean["Marks"].median())
print("After cleaning:", df_clean.shape)

plt.figure(figsize=(6, 4))
plt.hist(df_clean["Marks"], bins=6, edgecolor="black", color="seagreen")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Histogram of Marks")
plt.tight_layout()
plt.savefig("marks_histogram.png")

plt.figure(figsize=(6, 4))
plt.boxplot(df_clean["Marks"])
plt.ylabel("Marks")
plt.title("Boxplot of Marks")
plt.tight_layout()
plt.savefig("marks_boxplot.png")

plt.figure(figsize=(6, 4))
plt.scatter(df_clean["StudyHours"], df_clean["Marks"], color="darkorange")
plt.xlabel("StudyHours")
plt.ylabel("Marks")
plt.title("StudyHours vs. Marks")
plt.tight_layout()
plt.savefig("studyhours_vs_marks.png")

print("Correlation matrix:")
print(df_clean[["StudyHours", "Attendance(%)", "Marks"]].corr())

print("Average Marks and Attendance by Gender:")
print(df_clean.groupby("Gender")[["Marks", "Attendance(%)"]].mean())

print("Saved marks_histogram.png, marks_boxplot.png, studyhours_vs_marks.png")