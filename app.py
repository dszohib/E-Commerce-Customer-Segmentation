import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

st.set_page_config(page_title="Customer Segmentation (RFM)", layout="wide")

st.title("🛒 E-Commerce Customer Segmentation Dashboard (RFM + KMeans)")
st.write("This dashboard segments customers using RFM analysis and KMeans clustering.")

rfm_path = "reports/rfm_clusters.csv"

try:
    rfm = pd.read_csv(rfm_path)
except:
    st.error("❌ Cluster file not found. Please run model_training.py first.")
    st.stop()

st.subheader("📌 Clustered Customer Data")
st.dataframe(rfm.head(20))

st.subheader("📊 Cluster Distribution")
cluster_counts = rfm["Cluster"].value_counts()

st.bar_chart(cluster_counts)

st.subheader("📌 Cluster Summary (Average RFM)")
summary = rfm.groupby("Cluster")[["Recency", "Frequency", "Monetary"]].mean()
st.dataframe(summary)

st.subheader("💰 Top High Value Customers")
top_customers = rfm.sort_values("Monetary", ascending=False).head(20)
st.dataframe(top_customers)

st.subheader("📍 Scatter Plot: Frequency vs Monetary")

fig, ax = plt.subplots()
for cluster in rfm["Cluster"].unique():
    subset = rfm[rfm["Cluster"] == cluster]
    ax.scatter(subset["Frequency"], subset["Monetary"], label=f"Cluster {cluster}")

ax.set_xlabel("Frequency")
ax.set_ylabel("Monetary")
ax.legend()

st.pyplot(fig)
