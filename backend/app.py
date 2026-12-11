
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.predict import predict_demand, load_model


app = FastAPI(
    title="E-commerce Demand Predictor",
    description="AI-based product demand prediction API",
    version="1.0"
)


class Product(BaseModel):

    title: str = Field(min_length=2, max_length=200)

    description: str = Field(
        min_length=5,
        max_length=2000
    )

    category: str = Field(
        min_length=2,
        max_length=100
    )

    price: float = Field(
        gt=0,
        le=10000000
    )


@app.on_event("startup")
def startup_event():

    load_model()


@app.get("/")
def home():

    return {
        "message": "Welcome to E-commerce Demand Predictor API",
        "status": "Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/predict")
def predict(product: Product):

    try:

        product_data = product.model_dump()

        result = predict_demand(product_data)

        return {
            "success": True,
            "prediction": result
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
