\# Customer Churn Prediction API



\## Overview



This FastAPI application exposes a machine learning model that predicts customer churn risk.



\## Features



\* Health Check Endpoint

\* Single Customer Prediction

\* Batch Prediction

\* Input Validation using Pydantic

\* Model Loading from model.pkl



\## Installation



```bash

pip install -r requirements.txt

```



\## Run API



```bash

uvicorn app.main:app --reload

```



\## Endpoints



\### GET /health



Returns API status.



Example Response:



```json

{

&#x20; "status": "ok"

}

```



\### POST /predict



Returns churn probability and risk classification for a single customer.



\### POST /batch\_predict



Returns predictions for multiple customers.



\## Repository Structure



\* app/main.py

\* model.pkl

\* test\_api.py

\* monitoring\_plan.md

\* requirements.txt



\## Testing



```bash

pytest

```



\## Model Source



The API uses the Logistic Regression churn model developed in Part 3 of the project.





Project Structure:



main.py - FastAPI application entry point

model.pkl - Trained churn model

test\_api.py - API test cases

monitoring\_plan.md - Monitoring and responsible use plan



