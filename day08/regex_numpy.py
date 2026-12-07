import re
import numpy as np

# Exercise 1
text = "Contact an@gmail.com or binh@vlu.edu.vn"
domains = re.findall(r"@([\w.]+)", text)
print(domains)

# Exercise 2
text = "Phone: 0912345678"
result = re.sub(r"(\d{3})(\d{4})(\d{3})", r"\1****\3", text)
print(result)

# Exercise 3
s = np.array([[8, 7, 9], [6, 9, 8], [10, 8, 7]])
print("Total per student:", s.sum(axis=1))
print("Average per subject:", s.mean(axis=0))