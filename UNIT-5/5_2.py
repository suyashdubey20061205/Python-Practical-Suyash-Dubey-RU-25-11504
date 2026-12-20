
# Unit 5 - Q5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset
data = {
    'Name': [f'Student{i}' for i in range(1, 21)],
    'Python': [85, 70, 90, 65, 78, 88, 55, 92, 75, 80,
               60, 95, 72, 68, 84, 90, 76, 58, 82, 87],
    'Java': [80, 75, 88, 60, 82, 85, 65, 90, 70, 78,
             62, 92, 74, 72, 86, 88, 79, 55, 80, 84],
    'Maths': [90, 65, 85, 70, 75, 92, 60, 95, 80, 85,
             55, 90, 78, 68, 82, 94, 72, 62, 88, 86],
    'English': [75, 80, 78, 85, 70, 88, 65, 92, 75, 82,
                60, 90, 72, 78, 85, 87, 80, 68, 76, 84],
    'Science': [88, 72, 90, 65, 80, 85, 58, 95, 78, 82,
                62, 92, 75, 70, 86, 90, 77, 60, 84, 89]
}

df = pd.DataFrame(data)

# Calculate total and percentage
subjects = ['Python', 'Java', 'Maths', 'English', 'Science']

df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total'] / 5

# Assign grades
def grade(p):
    if p >= 90:
        return 'A'
    elif p >= 75:
        return 'B'
    elif p >= 60:
        return 'C'
    elif p >= 40:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(grade)

print("Student Performance:")
print(df)

# Subject-wise averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Grade distribution
grade_count = df['Grade'].value_counts().reindex(
    ['A', 'B', 'C', 'D', 'F'], fill_value=0
)

print("\nGrade Distribution:")
print(grade_count)

# Chart 1: Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(averages.index, averages.values,
               label='Average Marks')

plt.bar_label(bars, fmt='%.1f')

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis='y')
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
plt.figure(figsize=(7, 5))

explode = [0.1 if x == grade_count.max() else 0
           for x in grade_count]

plt.pie(grade_count, labels=grade_count.index,
        autopct='%1.1f%%', explode=explode)

plt.title("Grade Distribution")
plt.legend(title="Grades")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))

plt.hist(df['Percentage'], bins=5, edgecolor='black')

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis='y')
plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll Charts Saved Successfully!")
