import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("C:/Users/ELCOT/Desktop/Week4/data/student_data.csv")

# Analysis
highest = data["Marks"].max()
lowest = data["Marks"].min()
average = data["Marks"].mean()

print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", average)

# Bar Chart
plt.figure(figsize=(10,5))
plt.bar(data["Name"], data["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("bar_chart.png")
# Pie Chart
plt.figure(figsize=(6,6))
plt.pie(data["Marks"], labels=data["Name"], autopct="%1.1f%%")
plt.title("Marks Distribution")
plt.savefig("pie_chart.png")

plt.show()
