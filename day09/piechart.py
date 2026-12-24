import matplotlib.pyplot as plt

grades = ["A", "B", "C", "D"]
students = [25, 35, 30, 10]

fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(students, labels=grades, autopct="%1.1f%%", startangle=90, explode=(0.1, 0, 0, 0))

ax.set_title("Student Grade Distribution")
plt.show()