import os
import urllib.request

def download_dataset():
    os.makedirs("data/raw", exist_ok=True)

    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
    file_path = "data/raw/Online_Retail.xlsx"

    print("📥 Downloading dataset from UCI...")
    urllib.request.urlretrieve(url, file_path)

    print("✅ Dataset downloaded successfully!")
    print("Saved at:", file_path)

if __name__ == "__main__":
    download_dataset()
