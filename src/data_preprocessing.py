import os
import pandas as pd

def preprocess_data():
    input_path = "data/raw/Online_Retail.xlsx"
    output_path = "data/processed/cleaned_data.csv"

    os.makedirs("data/processed", exist_ok=True)

    print("📌 Loading Excel dataset...")
    df = pd.read_excel(input_path)

    print("Original Shape:", df.shape)

    df.dropna(inplace=True)

    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

    df.to_csv(output_path, index=False)

    print("✅ Data cleaned & saved successfully!")
    print("Cleaned Shape:", df.shape)
    print("Saved at:", output_path)

if __name__ == "__main__":
    preprocess_data()
