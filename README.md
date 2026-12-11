
# Multimodal Zero-Shot E-commerce Demand Predictor

## Project Overview

This project predicts the potential market demand of
new e-commerce products before their launch.

It uses machine learning and product information
to estimate demand and identify potential customers.

## Features

- New product demand prediction
- Product category analysis
- Price-based analysis
- Customer audience recommendations
- Product image upload and preview
- Interactive analytics dashboard
- REST API integration

## Technologies Used

- Python
- FastAPI
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Plotly
- TF-IDF

## Project Structure

zero-shot-ecommerce-predictor/
    dataset/
    models/
    backend/
    frontend/
    utils/
    requirements.txt
    README.md

## Installation

1. Clone or download the project.

2. Install dependencies:

   pip install -r requirements.txt

3. Train the ML model:

   python -m backend.predict

4. Start the backend:

   uvicorn backend.app:app --reload

5. Start the frontend in another terminal:

   streamlit run frontend/dashboard.py

## API Endpoint

POST /predict

Accepts:

- Product title
- Product description
- Product category
- Product price

Returns:

- Demand score
- Demand level
- Target audience

## Future Enhancements

- Sentence-BERT text embeddings
- CLIP image embeddings
- Two-tower recommendation model
- Real-world Amazon dataset
- Customer segmentation
- Sales forecasting
