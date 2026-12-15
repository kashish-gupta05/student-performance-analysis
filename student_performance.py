import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aman", "Riya", "Kashish", "Rahul", "Priya"],
    "Maths": [85, 92, 88, 65, 78],
    "Physics": [78, 89, 90, 70, 82],
    "Chemistry": [82, 95, 85, 60, 88]
}

df = pd.DataFrame(data)

df["Total"] = df[["Maths", "Physics", "Chemistry"]].sum(axis=1)
df["Average"] = df["Total"] / 3

df["Result"] = np.where(df["Average"] >= 40, "Pass", "Fail")

print("STUDENT PERFORMANCE ANALYSIS")
print(df)

print("\nClass Average:", round(df["Average"].mean(), 2))

topper = df.loc[df["Total"].idxmax()]

print("\nClass Topper:", topper["Name"])
print("Topper Marks:", topper["Total"])

df.to_csv("student_performance.csv", index=False)

print("\nCSV file saved successfully!")

subject_average = df[["Maths", "Physics", "Chemistry"]].mean()

plt.bar(df["Name"], df["Average"])
plt.title("Student Performance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.show()
