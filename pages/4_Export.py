import streamlit as st
import io
import pandas as pd

st.set_page_config(page_title="Export", layout="wide")
st.title('Export Results')

if 'df' not in st.session_state or st.session_state['df'] is None:
    st.info('Please go to the Home page (app) to upload or generate a dataset first.')
    st.stop()

freq = st.session_state.get('frequent_itemsets_raw')
if freq is None:
    freq = st.session_state.get('frequent_itemsets')

rules = st.session_state.get('rules_raw')
if rules is None:
    rules = st.session_state.get('rules')

if freq is None and rules is None:
    st.info('No analysis results available in session state. Run Apriori in the Market Basket page first.')
else:
    if st.button('Export frequent itemsets and rules to Excel'):
        # Prepare copies that convert non-serializable types (frozenset/set) to strings
        def set_to_str(x):
            if isinstance(x, (set, frozenset)):
                try:
                    return ','.join(sorted(map(str, x)))
                except Exception:
                    return str(x)
            return x

        buf = io.BytesIO()
        with pd.ExcelWriter(buf, engine='openpyxl') as writer:
            if freq is not None:
                try:
                    df_freq = freq.copy()
                    if 'itemsets' in df_freq.columns:
                        df_freq['itemsets'] = df_freq['itemsets'].apply(set_to_str)
                    df_freq.to_excel(writer, sheet_name='itemsets', index=False)
                except Exception:
                    # fallback: convert all columns to strings
                    freq.astype(str).to_excel(writer, sheet_name='itemsets', index=False)
            if rules is not None:
                try:
                    df_rules = rules.copy()
                    for col in ['antecedents', 'consequents']:
                        if col in df_rules.columns:
                            df_rules[col] = df_rules[col].apply(set_to_str)
                    df_rules.to_excel(writer, sheet_name='rules', index=False)
                except Exception:
                    rules.astype(str).to_excel(writer, sheet_name='rules', index=False)
        buf.seek(0)
        st.download_button('Download analysis.xlsx', data=buf, file_name='cafeteria_analysis.xlsx')
