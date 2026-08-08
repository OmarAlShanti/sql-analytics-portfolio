# SQL Analytics Portfolio

Eight analytical SQL queries on a realistic CRM database — the exact patterns I use
every day as a Solutions Engineer: churn, cohort retention, revenue, LTV, pipeline
funnel, and at-risk customer detection. SQLite-based, so it runs anywhere with zero setup.

## Why this project

In pre-sales, SQL is the demo. When a prospect asks "can your product show me which
customers are at risk?", the answer is a query like `08_at_risk_customers.sql`. This
portfolio is the analytical toolkit I'd bring into a solutions engineer seat.

## Run it

```bash
# No external dependencies — stdlib only
python data/generate_schema.py   # builds data/crm.db (2,000 customers + orders + deals)
python run_queries.py            # executes all 8 queries and prints results
```

## The queries

| File | Business question |
|---|---|
| 01_cohort_growth.sql | How many customers signed up each month, and how many are still active? |
| 02_churn_by_segment.sql | Which segment churns fastest? |
| 03_cohort_retention.sql | Retention rate by signup cohort |
| 04_revenue_by_segment.sql | Revenue trend by segment and month |
| 05_sales_funnel.sql | Pipeline value and counts by deal stage |
| 06_customer_ltv.sql | Average lifetime value by segment |
| 07_repeat_purchase.sql | Distribution of repeat purchases |
| 08_at_risk_customers.sql | Active customers whose recent revenue is collapsing (actionable list) |

## Schema

- `customers` — id, name, segment, signup_date, plan, churned, churn_date
- `orders` — id, customer_id, order_date, amount
- `deals` — id, customer_id, deal_name, stage, amount, close_date

## Skills demonstrated

SQL (aggregations, window-style logic, CTEs, joins) · churn & retention analytics ·
revenue analysis · pipeline funnel analysis · building runnable analytical tools
