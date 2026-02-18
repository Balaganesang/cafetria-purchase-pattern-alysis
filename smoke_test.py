from utils import generate_synthetic_dataset, transactions_from_df, run_apriori

# generate small dataset
df, prices = generate_synthetic_dataset(num_customers=100, days=7, avg_txn_per_day=20, seed=1)
print('Generated rows:', len(df))

transactions = transactions_from_df(df)
fi, rules, onehot = run_apriori(transactions, min_support=0.01)
print('Frequent itemsets:', fi.shape)
print('Rules:', rules.shape)

# show types in itemsets
if 'itemsets' in fi.columns:
    print('Sample itemset types:')
    print(type(fi.loc[fi.index[0],'itemsets']), fi.loc[fi.index[0],'itemsets'])

# convert frozenset to string like the app does
def set_to_str(x):
    if isinstance(x, (set, frozenset)):
        return ','.join(sorted(map(str, x)))
    return x

fi_disp = fi.copy()
if 'itemsets' in fi_disp.columns:
    fi_disp['itemsets'] = fi_disp['itemsets'].apply(set_to_str)

rules_disp = rules.copy()
for col in ['antecedents','consequents']:
    if col in rules_disp.columns:
        rules_disp[col] = rules_disp[col].apply(set_to_str)

print('Display-safe itemsets head:')
print(fi_disp.head())
print('Display-safe rules head:')
print(rules_disp.head())
