
const API_URL = "https://YOUR-RENDER-URL.onrender.com";

const form = document.getElementById("predictionForm");
const button = document.getElementById("predictBtn");
const statusText = document.getElementById("status");
const result = document.getElementById("result");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const product = {
        title: document.getElementById("title").value.trim(),
        description: document.getElementById("description").value.trim(),
        category: document.getElementById("category").value,
        price: Number(document.getElementById("price").value)
    };

    if (!product.title || !product.description || !product.category ||
        !Number.isFinite(product.price) || product.price < 0) {
        statusText.textContent = "Please enter valid product details.";
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing product...";
    statusText.textContent = "Connecting to the prediction server...";
    result.hidden = true;

    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(product)
        });

        if (!response.ok) {
            throw new Error(`Prediction failed (${response.status}).`);
        }

        const data = await response.json();

        document.getElementById("demandScore").textContent =
            Number(data.demand_score).toFixed(2) + " / 100";

        document.getElementById("demandLevel").textContent =
            data.demand_level + " Demand";

        document.getElementById("resultProduct").textContent =
            data.product_name ?? product.title;

        document.getElementById("resultCategory").textContent =
            data.category ?? product.category;

        document.getElementById("resultAudience").textContent =
            data.target_audience ?? "Not available";

        result.hidden = false;
        statusText.textContent = "Prediction completed successfully!";

    } catch (error) {
        statusText.textContent =
            "Unable to get prediction. Check your backend URL and server status.";
        console.error(error);
    } finally {
        button.disabled = false;
        button.textContent = "Predict Product Demand →";
    }
});
