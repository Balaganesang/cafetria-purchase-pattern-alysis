import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Overview", layout="wide")

st.title('Overview — Cafeteria Purchase Patterns')

# Ensure dataset is loaded in session state
if 'df' not in st.session_state or st.session_state['df'] is None:
    st.info('Please go to the Home page (app) to upload or generate a dataset first.')
    st.stop()

df = st.session_state['df']

st.subheader('Sample transactions')
st.dataframe(df.head(10))

col1, col2, col3 = st.columns(3)
col1.metric('Total transactions', f"{df['invoice_id'].nunique():,}")
col2.metric('Unique customers', f"{df['customer_id'].nunique():,}")
col3.metric('Total revenue', f"₹{df['total'].sum():,.2f}")

st.subheader('Top items')
top_n = st.slider('Top N items to show', min_value=5, max_value=30, value=10)
item_counts = df['items'].str.split('|').explode().value_counts()
fig1, ax1 = plt.subplots(figsize=(8,4))
item_counts.head(top_n).sort_values().plot(kind='barh', ax=ax1)
ax1.set_xlabel('Sales (count)')
st.pyplot(fig1)

st.subheader('Time series: Daily revenue')
try:
    daily = df.groupby('date')['total'].sum()
    st.line_chart(daily)
except Exception:
    st.info('date column not available in correct format for time series')
