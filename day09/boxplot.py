import matplotlib.pyplot as plt

class_A = [
  65, 70, 72, 75, 78,
  80, 82, 85, 88, 90
]

class_B = [
  45, 55, 60, 65, 70,
  72, 75, 80, 85, 100
]

fig, ax = plt.subplots(figsize=(8, 5))
ax.boxplot([class_A, class_B], tick_labels=["Class A", "Class B"], patch_artist=True)

ax.set_title("Exam Score Distribution")
ax.set_xlabel("Classes")
ax.set_ylabel("Exam Scores")

ax.grid(axis="y", alpha=0.3)
plt.show()