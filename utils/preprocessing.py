
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "dataset" / "products.csv"


def load_dataset():

    df = pd.read_csv(DATASET_PATH)

    required_columns = [
        "title",
        "description",
        "category",
        "price",
        "demand_score"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    df = df.drop_duplicates()

    df["title"] = df["title"].fillna("Unknown Product")
    df["description"] = df["description"].fillna("")
    df["category"] = df["category"].fillna("Other")

    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    df["demand_score"] = pd.to_numeric(
        df["demand_score"], errors="coerce"
    )

    df = df.dropna(
        subset=["price", "demand_score"]
    )

    df = df[df["price"] >= 0]

    df = df[
        df["demand_score"].between(0, 100)
    ]

    df["title"] = df["title"].astype(str)
    df["description"] = df["description"].astype(str)
    df["category"] = df["category"].astype(str)

    return df.reset_index(drop=True)


if __name__ == "__main__":

    data = load_dataset()

    print("Dataset loaded successfully!")
    print(data.head())

    print("\nDataset shape:", data.shape)
    print("\nMissing values:")
    print(data.isnull().sum())
