\# Monitoring Plan



\## Objective



The purpose of monitoring is to ensure that the churn prediction service continues to produce reliable predictions after deployment.



\## Data Drift Monitoring



Monitor changes in:



\* recency\_days

\* frequency\_180d

\* monetary\_180d

\* sessions\_30d

\* ticket\_count\_90d



Significant changes in feature distributions may indicate data drift.



\## Prediction Drift Monitoring



Track:



\* Average churn probability

\* Percentage of customers classified as high risk

\* Weekly prediction distribution



Unexpected shifts may indicate model degradation.



\## Business Outcome Monitoring



Monitor:



\* Actual churn rate

\* Retention campaign success rate

\* Conversion rate of targeted customers



These metrics help evaluate business value.



\## API Monitoring



Track:



\* API response time

\* Request volume

\* Error rate

\* Failed predictions



\## Retraining Triggers



Retraining should be considered when:



\* Model performance drops significantly.

\* Data distributions change.

\* Business KPIs deteriorate.

\* New customer behavior patterns emerge.



\## Review Frequency



Monthly monitoring review and quarterly model retraining review are recommended.



