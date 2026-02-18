import streamlit as st
import pandas as pd
from utils import generate_synthetic_dataset

st.set_page_config(page_title="Cafeteria Purchase Pattern Analysis — Home", layout="wide")

st.title('Cafeteria Purchase Pattern Analysis — Home')
st.markdown('Use this page to upload or generate a dataset. Navigate to the pages in the sidebar for analysis.')

with st.sidebar:
    st.header('Dataset (Home)')
    upload = st.file_uploader('Upload transactions CSV (cols: invoice_id,customer_id,date,items,total)', type=['csv'])
    st.write('Or generate a synthetic dataset:')
    num_customers = st.number_input('Number of customers', value=1000, min_value=50)
    days = st.number_input('Days of history', value=180, min_value=7)
    avg_txn_per_day = st.number_input('Avg transactions / day', value=200, min_value=10)
    gen_btn = st.button('Generate synthetic dataset')

if upload is not None:
    try:
        df = pd.read_csv(upload, parse_dates=['date'])
        st.session_state['df'] = df
        st.success(f'Loaded dataset into session state: {df.shape[0]} rows')
    except Exception as e:
        st.error(f'Failed to read uploaded CSV: {e}')

elif gen_btn:
    with st.spinner('Generating synthetic dataset...'):
        df, prices = generate_synthetic_dataset(int(num_customers), int(days), int(avg_txn_per_day))
    st.session_state['df'] = df
    st.success(f'Generated synthetic dataset and stored in session state: {df.shape[0]} rows')
    csv = df.to_csv(index=False)
    st.download_button('Download generated CSV', data=csv, file_name='cafeteria_txns.csv')

else:
    if 'df' not in st.session_state:
        st.info('Upload a CSV or generate a synthetic dataset from the sidebar to begin. Then open the analysis pages from the left sidebar.')
    else:
        df = st.session_state['df']
        st.success(f'Dataset present in session state: {df.shape[0]} rows — open other pages for analysis')

st.markdown('---')
st.caption('This app was split into multiple pages to avoid loading or computing everything on a single page. Use the left sidebar to switch pages: Overview, Market Basket, RFM & Clustering, and Export.')