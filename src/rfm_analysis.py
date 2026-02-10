import os
import pandas as pd

def generate_rfm():
    input_path = "data/processed/cleaned_data.csv"
    output_path = "data/processed/rfm_data.csv"

    print("📌 Loading cleaned dataset...")
    df = pd.read_csv(input_path)

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

    print("📌 Generating RFM features...")

    rfm = df.groupby("CustomerID").agg({
        "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
        "InvoiceNo": "count",
        "TotalPrice": "sum"
    }).reset_index()

    rfm.columns = ["CustomerID", "Recency", "Frequency", "Monetary"]

    os.makedirs("data/processed", exist_ok=True)
    rfm.to_csv(output_path, index=False)

    print("✅ RFM Data created successfully!")
    print("Saved at:", output_path)

if __name__ == "__main__":
    generate_rfm()
