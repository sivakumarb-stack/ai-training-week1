import pandas as pd

# Reading the IBM HR dataset
df = pd.read_csv("data/WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Displaying the first five rows
print(df.head())

# Checking total rows and columns
print("Dataset Shape:", df.shape)

# Displaying column names
print(df.columns.tolist())

# Checking missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Checking duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Checking data types
print("\nData Types:")
print(df.dtypes)

# Counting total employees
total_employees = len(df)

# Counting employees who left the company
left_employees = (df["Attrition"] == "Yes").sum()

# Counting employees who stayed
active_employees = (df["Attrition"] == "No").sum()

# Calculating attrition percentage
attrition_rate = (left_employees / total_employees) * 100

print("\nHR Attrition Analysis")
print("Total Employees:", total_employees)
print("Employees Left:", left_employees)
print("Employees Stayed:", active_employees)
print("Attrition Rate:", round(attrition_rate, 2), "%")

# Finding employees who left in each department
department_attrition = df[df["Attrition"] == "Yes"].groupby("Department").size()

print("\nDepartment-wise Attrition:")
print(department_attrition)

import matplotlib.pyplot as plt

# Creating department-wise attrition chart
plt.figure(figsize=(9, 5))

bars = plt.bar(
    department_attrition.index,
    department_attrition.values,
    color="skyblue"
)

plt.title("Department-wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Employees Left")

# Displaying values on bars
plt.bar_label(bars)

# Saving the chart
plt.tight_layout()
plt.savefig("department_attrition.png")
plt.show()

# Creating employee attrition pie chart
plt.figure(figsize=(7, 7))

plt.pie(
    [left_employees, active_employees],
    labels=["Employees Left", "Employees Stayed"],
    autopct="%1.2f%%",
    colors=["salmon", "lightgreen"],
    startangle=90
)

plt.title("Employee Attrition Percentage")

# Saving the pie chart
plt.tight_layout()
plt.savefig("attrition_pie_chart.png")
plt.show()