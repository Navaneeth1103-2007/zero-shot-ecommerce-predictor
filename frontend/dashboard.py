
import streamlit as st
import requests
import plotly.graph_objects as go

import os

API_URL = st.secrets.get(
    "API_URL",
    os.getenv("API_URL", "http://127.0.0.1:8000")
).rstrip("/")


st.set_page_config(
    page_title="AI Demand Predictor",
    page_icon="🛍️",
    layout="wide"
)


# Custom styling

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: white;
}

h1, h2, h3 {
    color: #ffffff;
}

div[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
}

.stButton button {
    background-color: #6366f1;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# Header

st.title("🛍️ AI E-commerce Demand Predictor")

st.markdown(
    "### Predict the market potential of a completely new product."
)

st.caption(
    "AI-powered product demand analysis using machine learning."
)

st.divider()


# Layout

left, right = st.columns([1, 1])


with left:

    st.subheader("📦 Product Information")

    with st.form("product_form"):

        title = st.text_input(
            "Product Name",
            placeholder="Example: Premium Wireless Earbuds"
        )

        description = st.text_area(
            "Product Description",
            placeholder="Describe the product features..."
        )

        category = st.selectbox(
            "Product Category",
            [
                "Electronics",
                "Fashion",
                "Accessories",
                "Home",
                "Other"
            ]
        )

        price = st.number_input(
            "Product Price (₹)",
            min_value=1.0,
            value=1499.0,
            step=100.0
        )

        uploaded_image = st.file_uploader(
            "Upload Product Image",
            type=["png", "jpg", "jpeg"]
        )

        submitted = st.form_submit_button(
            "🚀 Predict Product Demand",
            use_container_width=True
        )


with right:

    st.subheader("🖼️ Product Preview")

    if uploaded_image:

        image = Image.open(uploaded_image)

        st.image(
            image,
            caption="Uploaded Product Image",
            use_container_width=True
        )

    else:

        st.info(
            "Upload a product image to preview it here."
        )

    st.markdown("""
    **What our AI analyzes:**

    - Product title
    - Product description
    - Product category
    - Product price

    Image preview is available; image-based AI analysis
    will be integrated in a later version.
    """)


# Prediction

if submitted:

    if not title.strip() or not description.strip():

        st.error(
            "Please enter the product name and description."
        )

    else:

        product_data = {
            "title": title,
            "description": description,
            "category": category,
            "price": price
        }

        with st.spinner("Analyzing product demand..."):

            try:

                response = requests.post(
                    f"{API_URL}/predict",
                    json=product_data,
                    timeout=60
                )

                response.raise_for_status()

                result = response.json()["prediction"]

                st.session_state["result"] = result

            except requests.exceptions.RequestException as error:

                st.error(
                    f"Backend connection failed: {error}"
                )


# Display results

if "result" in st.session_state:

    result = st.session_state["result"]

    st.divider()

    st.header("📊 Demand Prediction Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Demand Score",
        f'{result["demand_score"]}/100'
    )

    col2.metric(
        "Demand Level",
        result["demand_level"]
    )

    col3.metric(
        "Product Price",
        f'₹{result["price"]:,.2f}'
    )

    st.subheader("🎯 Target Customer Audience")

    st.success(
        result["target_audience"]
    )

    st.subheader("📈 Demand Score Visualization")

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=result["demand_score"],
            title={
                "text": "Predicted Demand Score"
            },
            gauge={
                "axis": {
                    "range": [0, 100]
                },
                "bar": {
                    "color": "#6366f1"
                },
                "steps": [
                    {
                        "range": [0, 45],
                        "color": "#7f1d1d"
                    },
                    {
                        "range": [45, 75],
                        "color": "#92400e"
                    },
                    {
                        "range": [75, 100],
                        "color": "#166534"
                    }
                ]
            }
        )
    )

    fig.update_layout(
        paper_bgcolor="#101827",
        font_color="white",
        height=350
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "This is an experimental model prediction based "
        "on the supplied training dataset, not a guaranteed "
        "forecast of actual sales."
    )
