from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI(
    title="Customer Churn Prediction API",
    version="1.0"
)

model = joblib.load("model.pkl")

class CustomerInput(BaseModel):
    city_tier: str
    age_group: str
    acquisition_channel: str
    loyalty_tier: str | None = None
    preferred_category: str
    marketing_consent: str

    recency_days: int
    frequency_180d: int
    monetary_180d: float
    return_rate_180d: float
    avg_discount_pct_180d: float
    avg_rating_180d: float
    category_diversity_180d: int

    ticket_count_90d: int
    negative_ticket_rate_90d: float
    avg_resolution_hours_90d: float

    days_since_signup: int

    sessions_30d: int
    product_views_30d: int
    cart_adds_30d: int
    wishlist_adds_30d: int
    abandoned_carts_30d: int
    email_opens_30d: int
    campaign_clicks_30d: int
    last_visit_days_ago: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(customer: CustomerInput):

    data = pd.DataFrame([customer.model_dump()])

    probability = float(model.predict_proba(data)[0][1])
    prediction = int(model.predict(data)[0])

    if probability > 0.70:
        risk_level = "high"
    elif probability > 0.40:
        risk_level = "medium"
    else:
        risk_level = "low"

    explanation = []

    if customer.recency_days > 60:
        explanation.append("Customer has not purchased recently")

    if customer.sessions_30d < 5:
        explanation.append("Low recent engagement")

    if customer.ticket_count_90d > 2:
        explanation.append("High support ticket activity")

    if len(explanation) == 0:
        explanation.append("Customer shows healthy engagement patterns")

    return {
        "churn_probability": round(probability, 4),
        "predicted_class": prediction,
        "risk_level": risk_level,
        "risk_explanation": "; ".join(explanation)
    }


@app.post("/batch_predict")
def batch_predict(customers: list[CustomerInput]):

    results = []

    for customer in customers:

        data = pd.DataFrame([customer.model_dump()])

        probability = float(model.predict_proba(data)[0][1])
        prediction = int(model.predict(data)[0])

        results.append({
            "churn_probability": round(probability, 4),
            "predicted_class": prediction
        })

    return {"predictions": results}