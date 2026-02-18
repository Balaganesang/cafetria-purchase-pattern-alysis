import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
from utils import rfm_table

st.set_page_config(page_title="RFM", layout="wide")
st.title('RFM Segmentation & Clustering')

if 'df' not in st.session_state or st.session_state['df'] is None:
    st.info('Please go to the Home page (app) to upload or generate a dataset first.')
    st.stop()

df = st.session_state['df']

st.subheader('RFM table (sample)')
if st.button('Compute RFM'):
    rfm = rfm_table(df)
    st.session_state['rfm'] = rfm
    st.success('RFM computed and stored in session state')

if 'rfm' in st.session_state:
    rfm = st.session_state['rfm']
    st.write(rfm.head())
    n_clusters = st.slider('RFM clusters (KMeans)', 2, 8, 4)
    if st.button('Run KMeans'):
        scaler = MinMaxScaler()
        rfm_scaled = scaler.fit_transform(rfm[['Recency','Frequency','Monetary']])
        kmeans = KMeans(n_clusters=n_clusters, random_state=42).fit(rfm_scaled)
        rfm['cluster'] = kmeans.labels_
        st.session_state['rfm'] = rfm
        st.success('Clustering complete')

    if 'cluster' in rfm.columns:
        st.write('Cluster counts')
        st.bar_chart(rfm['cluster'].value_counts())
        st.write('Sample customers in cluster 0')
        st.dataframe(rfm[rfm['cluster']==0].head(10))
else:
    st.info('Compute RFM first')
