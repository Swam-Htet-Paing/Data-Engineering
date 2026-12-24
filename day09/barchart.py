import matplotlib.pyplot as plt

subjects = ["Mathematics", "English", "Physics", "IT", "History"]
scores = [87, 78, 90, 95, 72]

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(subjects, scores, width=0.6, edgecolor="black", color="skyblue")

ax.set_title("Average Student Scores")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Score")

ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
plt.show()