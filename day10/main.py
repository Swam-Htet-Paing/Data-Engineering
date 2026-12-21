import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student-mat.csv")
# print("First 5 students")
# print(df.head())
# print("\nDataset shape")
# print(df.shape)
# print("\nColumn names")
# print(df.columns.tolist())
# df.info()
# print(df.dtypes)
# print(df.describe())
# missing = df.isnull.sum()
# print(missing)
# print(df.duplicated.sum())
# print("G1: ", df["G1"].mean())
# print("G2: ", df["G2"].mean())
# print("G3: ", df["G3"].mean())
# print(df.groupby("sex")["G3"].mean())
# print(df.groupby("study")["G3"].mean())

plt.figure(figsize=(8,5))
sns.histplot(data=df, x="G3", bins=10, kde=True, color="skyblue")
plt.title("Distribution of Students' Final Grades")
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")

plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="studytime", y="G3")
plt.title("Final Grades by Study Time")
plt.xlabel("Study Time")
plt.ylabel("Final Grade (G3)")

plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="absences", y="G3", alpha=0.7)
plt.title("Absences vs Finall Grades")
plt.xlabel("Number of Absences")
plt.ylabel("Final Grade (G3)")

numeric_df = df.select_dtypes(include="number")
correlation_matrix = numeric_df.corr()
plt.figure(figsize=(12,9))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap")
plt.show()