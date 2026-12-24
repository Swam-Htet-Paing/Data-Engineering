# import numpy as np
import pandas as pd
import mlxtend
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules
from mlxtend.frequent_patterns import fpgrowth
# import matplotlib.pyplot as plt
# import seaborn as sns

transactions = []

with open("groceries.csv", encoding="utf-8") as f:
    for line in f:
        line = line.strip()

        if line:
            basket = line.split(",")
            transactions.append(basket)

print("Number of transactions:", len(transactions))
print("First basket:", transactions[0])
print("Third basket:", transactions[2])

te = TransactionEncoder()
encoded_array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(encoded_array, columns=te.columns_)
print(df.shape)
print(df.head())

item_support = df.mean().sort_values(ascending=False)
print(item_support.head(10))

frequent_itemsets = apriori(df, min_support=0.01, use_colnames=True)
print("Number of frequent itemsets:", len(frequent_itemsets))

rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.30
)
print("Number of rules:", len(rules))

# Convert frozensets into readable product names
def show_rules(data):
    result = data.copy()
    result["antecedents"] = result["antecedents"].apply(
        lambda items: ", ".join(sorted(items))
    )
    result["consequents"] = result["consequents"].apply(
        lambda items: ", ".join(sorted(items))
    )
    return result

columns = [
    "antecedents", "consequents",
    "support", "confidence", "lift"
]
top_rules = rules.sort_values("lift", ascending=False).head(5)
print("\nTop 5 rules by lift:")
print(show_rules(top_rules)[columns].to_string(index=False))

lift_traps = rules[
    (rules["confidence"] > 0.20) &
    (rules["lift"] < 1)
]
print(show_rules(lift_traps)[columns].head(10).to_string(index=False))

# for threshold in [0.05, 0.02, 0.01, 0.005]:
#     itemsets = apriori(
#         df,
#         min_support=threshold,
#         use_colnames=True
#     )
#     generated_rules = association_rules(
#         itemsets,
#         metric="confidence",
#         min_threshold=0.30
#     )
#     print(
#         "min_support =", threshold,
#         "| itemsets =", len(itemsets),
#         "| rules =", len(generated_rules)
#     )

frequent_fp = fpgrowth(df, min_support=0.01, use_colnames=True)
print("Apriori itemsets:", len(frequent_itemsets))
print("FP-Growth itemsets:", len(frequent_fp))