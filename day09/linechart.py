import matplotlib.pyplot as plt
import numpy as np

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
revenue = [120, 150, 130, 180, 220, 150]

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(months, revenue, marker="o", color="blue", linewidth=2, label="Monthly revenue")

ax.set_title("Monthly Revenue")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (Million VND)")

ax.legend()
ax.grid(alpha=0.3)
plt.show()