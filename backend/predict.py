
import joblib
import numpy as np

from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler
)
from sklearn.pipeline import Pipeline
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

from utils.preprocessing import load_dataset


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "demand_model.joblib"


def train_model():

    print("Loading dataset...")

    df = load_dataset()

    X = df[
        ["title", "description", "category", "price"]
    ]

    y = df["demand_score"]

    if len(df) < 5:
        raise ValueError("At least 5 products are required.")

    # Feature extraction

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "title",
                TfidfVectorizer(
                    max_features=100,
                    ngram_range=(1, 2)
                ),
                "title"
            ),
            (
                "description",
                TfidfVectorizer(
                    max_features=200
                ),
                "description"
            ),
            (
                "category",
                OneHotEncoder(
                    handle_unknown="ignore"
                ),
                ["category"]
            ),
            (
                "price",
                StandardScaler(),
                ["price"]
            )
        ]
    )

    # Machine learning pipeline

    model = Pipeline([
        ("features", preprocessor),
        ("regressor", Ridge(alpha=1.0))
    ])

    # Evaluation

    if len(df) >= 10:

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.25,
            random_state=42
        )

        evaluation_model = Pipeline([
            ("features", preprocessor),
            ("regressor", Ridge(alpha=1.0))
        ])

        evaluation_model.fit(X_train, y_train)

        predictions = evaluation_model.predict(X_test)

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        print("Mean Absolute Error:", round(mae, 2))

    # Train final model using all products

    model.fit(X, y)

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(model, MODEL_PATH)

    print("Model trained successfully!")

    return model


def load_model():

    if not MODEL_PATH.exists():
        return train_model()

    return joblib.load(MODEL_PATH)


def get_audience(category, price):

    category = category.lower()

    if category == "fashion":
        return "Young adults and fashion enthusiasts"

    elif category == "electronics":
        return "Technology enthusiasts and professionals"

    elif category == "home":
        return "Homeowners and household shoppers"

    elif category == "accessories":
        return "Students and working professionals"

    elif price < 500:
        return "Budget-conscious shoppers"

    else:
        return "General online shoppers"


def predict_demand(product):

    model = load_model()

    input_data = {
        "title": [product["title"]],
        "description": [product["description"]],
        "category": [product["category"]],
        "price": [float(product["price"])]
    }

    import pandas as pd

    input_df = pd.DataFrame(input_data)

    prediction = model.predict(input_df)[0]

    prediction = float(
        np.clip(prediction, 0, 100)
    )

    if prediction >= 75:
        demand = "High"

    elif prediction >= 45:
        demand = "Medium"

    else:
        demand = "Low"

    audience = get_audience(
        product["category"],
        float(product["price"])
    )

    return {
        "product_name": product["title"],
        "demand_score": round(prediction, 2),
        "demand_level": demand,
        "target_audience": audience,
        "price": float(product["price"]),
        "category": product["category"]
    }


if __name__ == "__main__":

    train_model()

    sample_product = {
        "title": "Premium Wireless Earbuds",
        "description": "Wireless earbuds with noise cancellation",
        "category": "Electronics",
        "price": 1799
    }

    result = predict_demand(sample_product)

    print("\nPrediction Result:")
    print(result)
