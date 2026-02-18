import numpy as np
import pandas as pd
from datetime import timedelta, datetime
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules


def generate_synthetic_dataset(num_customers=500, days=60, avg_txn_per_day=50, seed=42):
    np.random.seed(seed)
    base_date = datetime.now() - timedelta(days=days)
    items = [
        'Tea', 'Coffee', 'Sandwich', 'Burger', 'Fries', 'Pizza Slice', 'Samosa', 'Cookie',
        'Juice', 'Cold Drink', 'Idli', 'Dosa', 'Paratha', 'Wrap', 'Pasta', 'Cake', 'Salad'
    ]
    prices = {it: round(10 + np.random.rand() * 90, 2) for it in items}

    rows = []
    for d in range(days):
        date = (base_date + timedelta(days=d)).date()
        num_txn = max(1, int(np.random.poisson(avg_txn_per_day)))
        for t in range(num_txn):
            customer_id = f'C{np.random.randint(1, num_customers+1):05d}'
            basket_size = np.random.choice([1,2,3,4], p=[0.45,0.30,0.18,0.07])
            basket = list(np.random.choice(items, size=basket_size, replace=False))
            total = sum(prices[i] for i in basket)
            rows.append({
                'invoice_id': f'I{d:03d}{t:04d}',
                'customer_id': customer_id,
                'date': pd.Timestamp(date),
                'items': '|'.join(basket),
                'total': round(total,2)
            })
    df = pd.DataFrame(rows)
    return df, prices


def transactions_from_df(df):
    tx = df['items'].dropna().apply(lambda x: x.split('|'))
    return tx.tolist()


def run_apriori(transactions, min_support=0.01, use_colnames=True, rules_metric="confidence", rules_min_threshold=0.0):
    te = TransactionEncoder()
    te_ary = te.fit(transactions).transform(transactions)
    df_onehot = pd.DataFrame(te_ary, columns=te.columns_)
    frequent_itemsets = apriori(df_onehot, min_support=min_support, use_colnames=use_colnames)
    # Generate rules with a low threshold by default; the UI can filter them by confidence later
    rules = association_rules(frequent_itemsets, metric=rules_metric, min_threshold=rules_min_threshold)
    return frequent_itemsets, rules, df_onehot


def rfm_table(df):
    snapshot_date = df['date'].max() + pd.Timedelta(days=1)
    agg = df.groupby('customer_id').agg({
        'date': lambda x: (snapshot_date - x.max()).days,
        'invoice_id': 'nunique',
        'total': 'sum'
    }).reset_index()
    agg.columns = ['customer_id','Recency','Frequency','Monetary']
    return agg
