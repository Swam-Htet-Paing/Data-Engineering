import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('customer_preprocessing.csv')
print(df.head())
print("\nDataset Shape: ")
print(df.shape)
print("\nDataset Information: ")
print(df.info())
print("\n", df.describe())
print("\nMissing values:\n ", df.isnull().sum())
print("\nDuplications: ", df.duplicated().sum())

print("\nBefore dulpication removal: ", df.shape)
# ***Removing duplicates***
df = df.drop_duplicates()
print("After dulpication removal: ", df.shape)

# ***Fill missing values with median***
df["age"] =  df["age"].fillna(df["age"].median())
df["monthly_spending"] =  df["monthly_spending"].fillna(df["monthly_spending"].median())

# ***standardize gender values***
df["gender"] = df["gender"].replace({
  "male": "Male",
  "M": "Male",
  "F": "Female",
})
print("\n", df["gender"].value_counts())

# ***Fill missing gender with mode***
df["gender"] = df["gender"].fillna(df["gender"].mode()[0])

print("\nMissing values after cleaning:\n ", df.isnull().sum())
print("\n", df.head(10))
print("\n", df.info())

plt.figure(figsize=(8, 4))
sns.boxplot(x=df["monthly_spending"])
plt.title("Monthly Spending - Outlier Detection")
plt.xlabel("Monthly Spending")
# plt.show()

Q1 = df["monthly_spending"].quantile(0.25)
Q3 = df["monthly_spending"].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

outliers = df[
    (df["monthly_spending"] < lower_bound) |
    (df["monthly_spending"] > upper_bound)
]

print("Number of outliers:", len(outliers))
print(outliers[["customer_id", "monthly_spending"]])

df["monthly_spending_capped"] = df["monthly_spending"].clip(
    lower=lower_bound,
    upper=upper_bound
)
print(
    df[[
        "customer_id",
        "monthly_spending",
        "monthly_spending_capped"
    ]].tail(10)
)

print("Original maximum spending:", df["monthly_spending"].max())
print("Capped maximum spending:", df["monthly_spending_capped"].max())

categorical_cols = df.select_dtypes(include="object").columns
print("Categorical columns:")
print(categorical_cols)

df["gender_encoded"] = df["gender"].map({"Female": 0,"Male": 1})
print(df[["gender", "gender_encoded"]].head(10))

df_encoded = pd.get_dummies(df, columns=["city", "membership"], dtype=int)
print(df_encoded.head())

print("Original dataset shape:", df.shape)
print("Encoded dataset shape:", df_encoded.shape)

print("\nEncoded columns:")
print(df_encoded.columns.tolist())

print("\nData types:")
print(df_encoded.dtypes)

df_encoded = df_encoded.drop(columns=["customer_id", "gender"])
print(df_encoded.head())

numeric_cols = [
    "age",
    "monthly_spending",
    "monthly_spending_capped"
]
print(df_encoded[numeric_cols].describe())

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
df_encoded[[
    "age_scaled",
    "spending_scaled",
    "spending_capped_scaled"
]] = scaler.fit_transform(df_encoded[numeric_cols])

print(
    df_encoded[[
        "age_scaled",
        "spending_scaled",
        "spending_capped_scaled"
    ]].head()
)

from sklearn.preprocessing import MinMaxScaler

minmax_scaler = MinMaxScaler()
df_encoded[[
    "age_normalized",
    "spending_normalized"
]] = minmax_scaler.fit_transform(df_encoded[["age", "monthly_spending"]])

print(
    df_encoded[[
        "age_normalized",
        "spending_normalized"
    ]].head()
)

print("StandardScaler:")
print(df_encoded[
    ["age_scaled", "spending_scaled"]
].describe())

print("\nMinMaxScaler:")
print(df_encoded[
    ["age_normalized", "spending_normalized"]
].describe())

# Example Machine Learning workflow
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X = df_encoded[["age", "monthly_spending"]]
y = df_encoded["purchase"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

def categorize_age(age):
    if age < 25:
        return "Young"
    elif age <= 40:
        return "Adult"
    else:
        return "Senior"

def categorize_spending(spending):
    if spending < 2000:
        return "Low"
    elif spending < 4000:
        return "Medium"
    else:
        return "High"

df_encoded["age_group"] = df_encoded["age"].apply(categorize_age)
df_encoded["spending_level"] = df_encoded["monthly_spending"].apply(categorize_spending)
print(df_encoded[["age", "age_group"]].head(10))
df_encoded["is_high_spender"] = (df_encoded["monthly_spending"] >= 4000).astype(int)
print(df_encoded[["monthly_spending", "is_high_spender"]].head(10))

print("Age Group Distribution:")
print(df_encoded["age_group"].value_counts())

print("\nSpending Level Distribution:")
print(df_encoded["spending_level"].value_counts())

print("\nHigh Spender Distribution:")
print(df_encoded["is_high_spender"].value_counts())

plt.figure(figsize=(7, 4))
sns.countplot(
    data=df_encoded,
    x="spending_level",
    order=["Low", "Medium", "High"]
)
plt.title("Customer Distribution by Spending Level")
plt.xlabel("Spending Level")
plt.ylabel("Number of Customers")
plt.show()