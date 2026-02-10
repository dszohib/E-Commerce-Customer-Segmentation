import os
import pandas as pd

def analyze_clusters():
    input_path = "reports/rfm_clusters.csv"
    output_path = "reports/cluster_summary.csv"

    os.makedirs("reports", exist_ok=True)

    print("📌 Loading clustered data...")
    rfm = pd.read_csv(input_path)

    summary = rfm.groupby("Cluster")[["Recency", "Frequency", "Monetary"]].mean().reset_index()

    summary.to_csv(output_path, index=False)

    print("✅ Cluster Summary Generated!")
    print("Saved at:", output_path)

if __name__ == "__main__":
    analyze_clusters()
