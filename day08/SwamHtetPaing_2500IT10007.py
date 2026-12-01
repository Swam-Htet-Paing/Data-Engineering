import numpy as np
import re

print("Regex")
print("Exercise 1")
print(re.findall(r"\d+", "Order 15 costs 230 dollars"))

print("\nExercise 2")
print(re.findall(r"\b[A-Z]\w+\b", "Hanoi and Saigon are cities in Vietnam"))

print("\nExercise 3")
string_list = ["123456", "12345", "12a456"]
for string_i in string_list:
  if re.fullmatch(r'\d{6}', string_i):
    print(string_i, "True")
  else:
    print(string_i, "False")

print("\nExercise 4")
print(re.findall(r"\b[a-zA-Z]{4}\b", "I like to code in Python every day"))

print("\nExercise 5")
print(len(re.findall(r"\bpython\b", "Python is fun. I love python. PYTHON!", flags=re.IGNORECASE)))

print("\nExercise 6")
print(re.sub(r"\s+", " ", "Hello world from VLU"))

print("\nExercise 7")
print(re.split(r"\s*[,;]\s*", "red,green; blue ,yellow"))

print("\nExercise 8")
print(re.findall(r"#\w+", "Learning #Python and #AI is #fun2026"))

print("\nExercise 9")
print(re.findall(r"\d{2}/\d{2}/(\d{4})", "Born 15/08/2005, graduated 30/06/2027"))

print("\nExercise 10")
print(re.sub(r"(\d{2})-(\d{2})-(\d{4})", r"\3/\2/\1", "Today is 01-12-2026"))

print("\nNumpy")
print("Exercise 1")
print(np.arange(0,10))

print("\nExercise 2")
print(np.full((3,3), 7))

print("\nExercise 3")
m = np.array(([1, 2, 3], [4, 5, 6]))
print(m.shape, m.ndim, m.size)

print("\nExercise 4")
a = np.array([1, 2, 3, 4, 5])
print(a[::-1])

print("\nExercise 5")
print(a[-3:])

print("\nExercise 6")
b = np.array([1, 2, 3, 4])
print(b * 2)
print(b + 10)

print("\nExercise 7")
c = np.array([5, 3, 8, 1, 9])
print(c.sum(), c.mean(), c.max(), c.min())

print("\nExercise 8")
d = np.array([12, 75, 40, 90, 33, 60])
print(d[d > 50])

print("\nExercise 9")
arr = np.arange(1, 13)
arr_shaped = arr.reshape(3, 4)
print(arr_shaped)
print(arr_shaped[1])
print(arr_shaped[:,-1])

print("\nExercise 10")
f = np.array([[1, 2], [3, 4], [5,6]])
print("Row sums: ", f.sum(axis=1))
print("Column sums: ", f.sum(axis=0))