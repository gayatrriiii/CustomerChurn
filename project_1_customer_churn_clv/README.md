# Customer Lifetime Value & Churn Prediction

## Business Problem
A subscription/e-commerce company wants to identify high-value customers who are likely to churn so the marketing team can target retention campaigns.

## Tools Used
- Python: pandas, scikit-learn
- SQL: customer segmentation and churn analysis
- Excel/Power BI/Tableau-ready CSV outputs

## Dataset
`data/customer_subscriptions.csv` contains synthetic customer transaction and engagement data.

## Key Features
- Data cleaning and missing value handling
- Estimated Customer Lifetime Value calculation
- Customer segmentation into High, Medium, and Low value groups
- Churn prediction using Logistic Regression
- Risk buckets for marketing action

## Folder Structure
```text
data/       raw dataset
src/        Python analysis script
sql/        SQL queries for analysis
outputs/    generated reports and scored customers
```

## How to Run
```bash
pip install -r requirements.txt
python src/churn_clv_analysis.py
```

## Outputs
- `outputs/customer_churn_scores.csv`
- `outputs/segment_summary.csv`
- `outputs/model_report.txt`

## Business Recommendations
- Prioritize High CLV + High Risk customers for retention offers.
- Investigate customers with low email engagement and high support tickets.
- Use risk buckets to personalize campaigns.
