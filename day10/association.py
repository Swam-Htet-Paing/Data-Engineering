import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

df = pd.read_csv("groceries_python.csv")

print("First 5 rows:")
print(df.head(5))
print("Total number of transactions:", len(df))

transactions = []
for items_str in df["Items"]:
    items = [item.strip() for item in str(items_str).split(";") if item.strip()]
    transactions.append(items)

unique_products = sorted({item for tx in transactions for item in tx})
print(f"\nUnique products ({len(unique_products)}):")
print(unique_products)

te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
basket = pd.DataFrame(te_array, columns=te.columns_)

frequent_itemsets_020 = apriori(basket, min_support=0.20, use_colnames=True)
frequent_itemsets = apriori(basket, min_support=0.15, use_colnames=True)

print("\nFrequent itemsets (min_support=0.20):", len(frequent_itemsets_020))
print("Frequent itemsets (min_support=0.15):", len(frequent_itemsets))
print(frequent_itemsets.sort_values(by="support", ascending=False))
# setting the min support lower than the first value increases the number of frequent itemsets that meet the threshold
# but also increases the number of itemsets that are less relevant.

multi_itemsets = frequent_itemsets[frequent_itemsets["itemsets"].apply(len) >= 2].copy()
multi_itemsets = multi_itemsets.sort_values(by="support", ascending=False)
print("\nFrequent itemsets (>= 2 products):")
print(multi_itemsets)

rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.50)

filtered_rules = rules[rules["lift"] > 1.0].copy()
filtered_rules = filtered_rules.sort_values(by="confidence", ascending=False)
print("\nFiltered association rules (lift > 1.0):")
print(filtered_rules[["antecedents", "consequents", "support", "confidence", "lift"]])

top_rules = filtered_rules.head(10)
print("\nTop 10 rules by confidence:")
print(top_rules[["antecedents", "consequents", "support", "confidence", "lift"]])

save_rules = filtered_rules.copy()
save_rules["antecedents"] = save_rules["antecedents"].apply(lambda s: ", ".join(sorted(s)))
save_rules["consequents"] = save_rules["consequents"].apply(lambda s: ", ".join(sorted(s)))
save_rules.to_csv("association_rules.csv", index=False)
print("\nSaved association_rules.csv")