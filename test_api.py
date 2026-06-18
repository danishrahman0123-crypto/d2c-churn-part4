from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_predict_endpoint():

    payload = {
        "city_tier":"Tier 1",
        "age_group":"25-34",
        "acquisition_channel":"Instagram",
        "loyalty_tier":"Silver",
        "preferred_category":"Skin Care",
        "marketing_consent":"Yes",
        "recency_days":20,
        "frequency_180d":5,
        "monetary_180d":3000,
        "return_rate_180d":0.05,
        "avg_discount_pct_180d":0.15,
        "avg_rating_180d":4.5,
        "category_diversity_180d":3,
        "ticket_count_90d":1,
        "negative_ticket_rate_90d":0.0,
        "avg_resolution_hours_90d":5,
        "days_since_signup":500,
        "sessions_30d":15,
        "product_views_30d":60,
        "cart_adds_30d":5,
        "wishlist_adds_30d":2,
        "abandoned_carts_30d":1,
        "email_opens_30d":4,
        "campaign_clicks_30d":1,
        "last_visit_days_ago":3
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

def test_batch_predict():
    response = client.post("/batch_predict", json=[])
    assert response.status_code == 200