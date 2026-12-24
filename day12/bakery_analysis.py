import pandas as pd
from mlxtend.frequent_patterns import association_rules, fpgrowth
from mlxtend.preprocessing import TransactionEncoder

# 1. Load CSV and inspect columns
file_path = "BreadBasket_DMS.csv"
df = pd.read_csv(file_path)

print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.head())

# 2. Remove rows where Item is NONE
df_clean = df[
    df["Item"].notna() & (df["Item"].astype(str).str.strip().str.upper() != "NONE")
].copy()
df_clean["Item"] = df_clean["Item"].astype(str).str.strip()

print(f"Rows before cleaning: {len(df)}, after removing NONE: {len(df_clean)}")

# 3. Group remaining items by Transaction (one basket per receipt)
transactions = df_clean.groupby("Transaction")["Item"].apply(list).tolist()
print(f"Total baskets (transactions): {len(transactions)}")

# 4. Use TransactionEncoder to create a Boolean DataFrame
te = TransactionEncoder()
te_array = te.fit_transform(transactions)
basket_df = pd.DataFrame(te_array, columns=te.columns_)
print("Boolean DataFrame shape:", basket_df.shape)

# 5. Run FP-Growth with at least three minimum support values
min_supports = [0.01, 0.02, 0.05]
rules_by_support = {}

for min_sup in min_supports:
    freq_itemsets = fpgrowth(basket_df, min_support=min_sup, use_colnames=True)
    rules = association_rules(freq_itemsets, metric="confidence", min_threshold=0.1)
    rules_by_support[min_sup] = rules

    # 6. Filter rules involving Coffee
    coffee_rules = rules[
        rules["antecedents"].apply(lambda s: "Coffee" in s)
        | rules["consequents"].apply(lambda s: "Coffee" in s)
    ].sort_values(by="lift", ascending=False)

    print(f"\n--- min_support={min_sup} ---")
    print(f"Frequent itemsets: {len(freq_itemsets)} | Total rules: {len(rules)} | Coffee rules: {len(coffee_rules)}")
    print(
        coffee_rules[["antecedents", "consequents", "support", "confidence", "lift"]].head(10)
    )

# 7. Compare Coffee -> Bread vs. Toast -> Coffee (using min_support=0.01)
comparison_rules = rules_by_support[0.01]
targets = [
    (frozenset({"Coffee"}), frozenset({"Bread"})),
    (frozenset({"Toast"}), frozenset({"Coffee"})),
]

print("\n=== Rule Comparison (min_support=0.01) ===")
for ant, cons in targets:
    match = comparison_rules[
        (comparison_rules["antecedents"] == ant)
        & (comparison_rules["consequents"] == cons)
    ]
    if match.empty:
        print(f"{set(ant)} -> {set(cons)}: Not found at this threshold")
    else:
        row = match.iloc[0]
        print(
            f"{set(ant)} -> {set(cons)} | "
            f"support={row['support']:.4f}, "
            f"confidence={row['confidence']:.4f}, "
            f"lift={row['lift']:.4f}"
        )

# coffee -> Bread has high co-occurrence volume, 
# but negative lift (< 1): buying Coffee actually lowers the likelihood of Bread 
# relative to Bread's baseline popularity (0.3272).