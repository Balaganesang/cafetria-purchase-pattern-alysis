import streamlit as st
import pandas as pd
import io
from utils import transactions_from_df, run_apriori

st.set_page_config(page_title="Market Basket", layout="wide")
st.title('Market Basket Analysis')

if 'df' not in st.session_state or st.session_state['df'] is None:
    st.info('Please go to the Home page (app) to upload or generate a dataset first.')
    st.stop()

df = st.session_state['df']

# Pre-compute transactions (cheap) so we can show helpful stats
transactions = transactions_from_df(df)
tx_count = len(transactions)
unique_items = len({it for basket in transactions for it in basket}) if tx_count > 0 else 0
st.markdown(f"**Transactions:** {tx_count}  •  **Unique items:** {unique_items}")

min_possible_support = 1.0 / tx_count if tx_count > 0 else 1e-6

min_support = st.slider('Minimum support', min_value=0.0005, max_value=0.1, value=max(0.005, min_possible_support), step=0.0005)
min_confidence = st.slider('Minimum confidence (for rules shown)', min_value=0.1, max_value=1.0, value=0.4, step=0.05)

if st.button('Run Apriori'):
    with st.spinner('Running Apriori...'):
        frequent_itemsets, rules, onehot = run_apriori(transactions, min_support=min_support, rules_min_threshold=0.0)

    # Convert frozenset/set columns to string-safe representations for display and storage
    def set_to_str(x):
        if isinstance(x, (set, frozenset)):
            try:
                return ','.join(sorted(map(str, x)))
            except Exception:
                return str(x)
        return x

    # Make display-safe copies
    fi_disp = frequent_itemsets.copy()
    if 'itemsets' in fi_disp.columns:
        fi_disp['itemsets'] = fi_disp['itemsets'].apply(set_to_str)

    rules_disp = rules.copy()
    for col in ['antecedents', 'consequents']:
        if col in rules_disp.columns:
            rules_disp[col] = rules_disp[col].apply(set_to_str)

    # Store both raw and display-safe versions in session_state
    st.session_state['frequent_itemsets_raw'] = frequent_itemsets
    st.session_state['rules_raw'] = rules
    st.session_state['frequent_itemsets'] = fi_disp
    st.session_state['rules'] = rules_disp
    st.session_state['onehot'] = onehot
    st.success('Apriori finished — results stored in session state')
    st.info(f"Found {len(frequent_itemsets)} frequent itemsets and {len(rules)} rules (unfiltered)")

    # Show distribution of itemset sizes; if all itemsets are size 1, association rules cannot be formed
    if 'itemsets' in frequent_itemsets.columns:
        size_counts = frequent_itemsets['itemsets'].apply(lambda x: len(x)).value_counts().sort_index()
        st.write('Frequent itemset size distribution')
        st.table(size_counts)

# Auto-tune support: try progressively smaller supports until itemsets/rules are found (bounded tries)
if st.button('Auto-find support'):
    if tx_count == 0:
        st.warning('No transactions to analyze')
    else:
        candidates = []
        # try a few decreasing scales
        for div in [1, 2, 5, 10, 50, 100]:
            s = max(min_possible_support, min_support / div)
            candidates.append(s)
        # ensure unique and sorted (largest to smallest)
        candidates = sorted(set(candidates), reverse=True)
        found = False
        for s in candidates:
            with st.spinner(f'Trying support={s:.6f} ...'):
                fi_try, rules_try, onehot_try = run_apriori(transactions, min_support=s, rules_min_threshold=0.0)
            if not fi_try.empty:
                # keep this result
                def set_to_str(x):
                    if isinstance(x, (set, frozenset)):
                        try:
                            return ','.join(sorted(map(str, x)))
                        except Exception:
                            return str(x)
                    return x

                fi_disp = fi_try.copy()
                if 'itemsets' in fi_disp.columns:
                    fi_disp['itemsets'] = fi_disp['itemsets'].apply(set_to_str)

                rules_disp = rules_try.copy()
                for col in ['antecedents', 'consequents']:
                    if col in rules_disp.columns:
                        rules_disp[col] = rules_disp[col].apply(set_to_str)

                st.session_state['frequent_itemsets_raw'] = fi_try
                st.session_state['rules_raw'] = rules_try
                st.session_state['frequent_itemsets'] = fi_disp
                st.session_state['rules'] = rules_disp
                st.session_state['onehot'] = onehot_try
                st.success(f'Found {len(fi_try)} frequent itemsets with support={s:.6f} (rules: {len(rules_try)})')
                found = True
                break
        if not found:
            st.warning('Auto-find did not find frequent itemsets with the tried supports. Try lowering the starting support slider further or reduce dataset size for testing.')

if 'frequent_itemsets' in st.session_state or 'frequent_itemsets_raw' in st.session_state:
    # Be defensive: prefer a display-safe copy, but convert on-the-fly if only raw is present
    def set_to_str(x):
        if isinstance(x, (set, frozenset)):
            try:
                return ','.join(sorted(map(str, x)))
            except Exception:
                return str(x)
        return x

    fi = None
    if 'frequent_itemsets' in st.session_state and st.session_state['frequent_itemsets'] is not None:
        fi = st.session_state['frequent_itemsets']
    elif 'frequent_itemsets_raw' in st.session_state and st.session_state['frequent_itemsets_raw'] is not None:
        fi = st.session_state['frequent_itemsets_raw'].copy()
        if 'itemsets' in fi.columns:
            fi['itemsets'] = fi['itemsets'].apply(set_to_str)

    st.write('Frequent itemsets (top 20 by support)')
    if fi is None or fi.empty:
        st.warning('No frequent itemsets found with this support threshold. Lower the support.')
    else:
        st.dataframe(fi.sort_values('support', ascending=False).head(20))

if 'rules' in st.session_state:
    rules = st.session_state['rules']
    st.write('Association rules')
    if rules.empty:
        st.warning('No rules found. Try lowering min_support or confidence.')
    else:
        rules_disp = rules[(rules['confidence']>=min_confidence)].sort_values(['lift','confidence'], ascending=False)
        st.dataframe(rules_disp[['antecedents','consequents','support','confidence','lift']].head(50))

    # Recommendations (use raw rules for logical checks)
    st.subheader('Rule-based Recommendations')
    onehot = st.session_state.get('onehot')
    rules_raw = st.session_state.get('rules_raw')
    if onehot is not None:
        selected = st.multiselect('Customer bought (select items):', options=onehot.columns.tolist())
        if selected and rules_raw is not None:
            sel = frozenset(selected)
            recs = set()
            for _, r in rules_raw.iterrows():
                a = r.get('antecedents')
                c = r.get('consequents')
                if isinstance(a, (set, frozenset)) and isinstance(c, (set, frozenset)):
                    if a.issubset(sel) and not c.issubset(sel):
                        recs |= set(c)
            if recs:
                st.write('Recommended items:', list(recs))
            else:
                st.write('No recommendations found from current rules.')
else:
    st.info('Run Apriori to compute frequent itemsets and rules')
