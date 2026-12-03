import pandas as pd
import matplotlib.pyplot as plt

# Reading employee data
df = pd.read_csv("employees.csv")

# Checking the dataset
print(df.head())
print(df.columns)

# Calculating average salary for each department
avg_salary = df.groupby("department")["salary"].mean()

# Creating the bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values, color="skyblue")

# Adding title and axis labels
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Displaying salary values on each bar
plt.bar_label(bars, fmt="%.0f", padding=3)

# Saving the chart as PNG
plt.tight_layout()
plt.savefig("bar_chart.png")

# Displaying the chart
plt.show()

# Creating histogram for employee salaries
plt.figure(figsize=(8, 5))

# Dividing salaries into 5 ranges
plt.hist(df["salary"], bins=5, color="lightgreen",
         edgecolor="black")

# Adding title and labels
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

# Saving histogram as PNG
plt.tight_layout()
plt.savefig("histogram.png")

# Displaying the histogram
plt.show()

# Creating scatter plot
plt.figure(figsize=(8, 5))

# Separating employees based on department
for department, group in df.groupby("department"):

    # Plotting ID and salary for each department
    plt.scatter(group["id"], group["salary"],
                label=department)

# Adding title and axis labels
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

# Displaying department names
plt.legend()

# Saving scatter plot as PNG
plt.tight_layout()
plt.savefig("scatter_plot.png")

# Displaying the chart
plt.show()

# Monthly sales data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

# Creating the line chart
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o", color="blue")

# Adding title and axis labels
plt.title("Monthly Sales Report")
plt.xlabel("Month")
plt.ylabel("Sales")

# Adding grid lines
plt.grid(True)

# Saving the line chart as PNG
plt.tight_layout()
plt.savefig("line_chart.png")

# Displaying the chart
plt.show()

# Bonus - Displaying all four charts in one figure
fig, ax = plt.subplots(2, 2, figsize=(12, 8))

# 1. Bar chart
bars = ax[0, 0].bar(avg_salary.index, avg_salary.values,
                    color="skyblue")
ax[0, 0].set_title("Average Salary per Department")
ax[0, 0].set_xlabel("Department")
ax[0, 0].set_ylabel("Average Salary")
ax[0, 0].bar_label(bars, fmt="%.0f")

# 2. Histogram
ax[0, 1].hist(df["salary"], bins=5,
              color="lightgreen", edgecolor="black")
ax[0, 1].set_title("Salary Distribution")
ax[0, 1].set_xlabel("Salary")
ax[0, 1].set_ylabel("Number of Employees")

# 3. Scatter plot
for department, group in df.groupby("department"):
    ax[1, 0].scatter(group["id"], group["salary"],
                     label=department)

ax[1, 0].set_title("Employee ID vs Salary")
ax[1, 0].set_xlabel("Employee ID")
ax[1, 0].set_ylabel("Salary")
ax[1, 0].legend()

# 4. Line chart
ax[1, 1].plot(months, sales, marker="o", color="blue")
ax[1, 1].set_title("Monthly Sales Report")
ax[1, 1].set_xlabel("Month")
ax[1, 1].set_ylabel("Sales")
ax[1, 1].grid(True)

# Adjusting the layout
plt.tight_layout()

# Saving all four charts in one image
plt.savefig("bonus_subplots.png")

# Displaying the combined charts
plt.show()