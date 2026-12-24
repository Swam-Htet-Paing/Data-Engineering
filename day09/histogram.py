import matplotlib.pyplot as plt

scores = [
  45, 50, 55, 58, 60, 62,
  65, 67, 68, 69, 70, 72,
  73, 75, 76, 78, 80, 82,
  83, 85, 86, 88, 90, 91,
  92, 93, 95, 96, 98, 100
]

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(scores, bins=5, color="orange", edgecolor="black")

ax.set_title("Distribution of student Exam Scores")
ax.set_xlabel("Exam Scores")
ax.set_ylabel("Number of Students")

ax.grid(axis="y", alpha=0.3)
plt.show()