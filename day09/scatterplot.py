import matplotlib.pyplot as plt

study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
exam_scores = [45, 50, 55, 60, 65, 70, 75, 80, 88, 95]

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(study_hours, exam_scores, color="green", marker="o", s=80, label="Students")

ax.set_title("Study Hours vs Exam Scores")
ax.set_xlabel("Study Hours")
ax.set_ylabel("Exam Scores")

ax.legend()
ax.grid(alpha=0.3)
plt.show()