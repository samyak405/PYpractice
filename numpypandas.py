
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Accept input from user

names = []
marks = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)

    name = input("Enter student name: ")
    mark = float(input("Enter marks: "))

    names.append(name)
    marks.append(mark)


# STEP 2: NumPy calculations

arr = np.array(marks)

print("\n----- NUMPY ANALYSIS -----")

print("All Marks:", arr)
print("Total Marks:", np.sum(arr))
print("Average Marks:", np.mean(arr))
print("Highest Marks:", np.max(arr))
print("Lowest Marks:", np.min(arr))
print("Standard Deviation:", np.std(arr))


# STEP 3: Pandas DataFrame

df = pd.DataFrame({
    "Name": names,
    "Marks": arr
})

df["Result"] = np.where(
    df["Marks"] >= 40,
    "Pass",
    "Fail"
)

print("\n----- PANDAS ANALYSIS -----")

print("\nStudent Data:")
print(df)

print("\nStudents scoring above 70:")
print(df[df["Marks"] > 70])

print("\nSorted by marks:")
print(df.sort_values("Marks", ascending=False))

print("\nResult Count:")
print(df["Result"].value_counts())


# STEP 4: Matplotlib Visualization

# Bar chart
plt.figure(figsize=(8, 5))
plt.bar(names, marks)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


# Histogram
plt.figure(figsize=(8, 5))
plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()


# Pie chart
plt.figure(figsize=(6, 6))
df["Result"].value_counts().plot.pie(
    autopct="%1.1f%%"
)
plt.title("Pass and Fail Distribution")
plt.ylabel("")
plt.show()


# STEP 5: Save results to CSV

df.to_csv("student_results.csv", index=False)

print("\nData saved successfully!")
