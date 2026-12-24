import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

x = np.linspace(0, 10, 100)
y_sin = np.sin(x)
y_cos = np.cos(x)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y_sin, label="sin(x)", color="blue", linewidth=2)
ax.plot(x, y_cos, label="cos(x)", color="orange", linestyle="--", linewidth=2)

ax.set_title("Sine and Cosine Function")
ax.set_xlabel("X values")
ax.set_ylabel("Y values")

ax.legend()
ax.grid(alpha=0.3) # transparency 30%
plt.savefig("sine_cosine.png", dpi=150) # dots per inch (defines resolution)
plt.show()
