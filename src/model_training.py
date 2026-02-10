import os
import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def train_kmeans():
    input_path = "data/processed/rfm_data.csv"

    os.makedirs("models", exist_ok=True)
    os.makedirs("reports", exist_ok=True)   # ✅ FIX

    print("📌 Loading RFM dataset...")
    rfm = pd.read_csv(input_path)

    X = rfm[["Recency", "Frequency", "Monetary"]]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    print("📌 Training KMeans model...")

    kmeans = KMeans(n_clusters=4, random_state=42)
    rfm["Cluster"] = kmeans.fit_predict(X_scaled)

    joblib.dump(kmeans, "models/kmeans_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")

    rfm.to_csv("reports/rfm_clusters.csv", index=False)

    print("✅ KMeans model trained & saved!")
    print("Saved model: models/kmeans_model.pkl")
    print("Saved scaler: models/scaler.pkl")
    print("Saved clustered RFM data: reports/rfm_clusters.csv")

if __name__ == "__main__":
    train_kmeans()
