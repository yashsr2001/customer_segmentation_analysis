import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.rfm import preprocess, create_rfm
from src.clustering import apply_kmeans
from src.churn import add_churn_flag
from src.rfm import preprocess, create_rfm, add_rfm_scores, segment_customers



st.set_page_config(page_title="Customer Segmentation", layout="wide")

st.title("👥 Customer Segmentation Analysis")

st.markdown("Upload Online Retail dataset to segment customers")

uploaded_file = st.file_uploader("Upload Retail CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, encoding='ISO-8859-1')

    # Clean
    df = preprocess(df)

    # Remove invalid values
    df = df[df['Quantity'] > 0]
    df = df[df['UnitPrice'] > 0]

    rfm = create_rfm(df)

    # 👉 KMeans ONLY on numeric columns
    rfm, model = apply_kmeans(rfm)

    # 👉 Then add business logic
    rfm = add_rfm_scores(rfm)
    rfm = segment_customers(rfm)

    # Churn
    rfm = add_churn_flag(rfm)

    st.subheader("📊 RFM Table")
    st.dataframe(rfm.head())

    # Cluster Distribution
    st.subheader("📊 Customer Segments")

    fig, ax = plt.subplots()
    sns.countplot(x='Cluster', data=rfm, ax=ax)
    st.pyplot(fig)

    # Monetary Distribution
    st.subheader("💰 Revenue by Segment")

    fig, ax = plt.subplots()
    sns.boxplot(x='Cluster', y='Monetary', data=rfm, ax=ax)
    st.pyplot(fig)

    # Churn
    st.subheader("🚨 Churn Risk")

    fig, ax = plt.subplots()
    sns.countplot(x='Churn_Risk', data=rfm, ax=ax)
    st.pyplot(fig)

    # Insights
    st.subheader("📌 Insights")

    st.write("• High-value customers have high frequency and monetary value")
    st.write("• Customers with high recency are at risk of churn")
    st.write("• Segmentation helps in targeted marketing")

else:
    st.warning("Please upload Online Retail dataset")