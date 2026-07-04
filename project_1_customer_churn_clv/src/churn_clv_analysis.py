import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / 'data' / 'customer_subscriptions.csv'
OUT = BASE / 'outputs'
OUT.mkdir(exist_ok=True)

def load_and_clean(path=DATA):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()
    df['signup_date'] = pd.to_datetime(df['signup_date'])
    df['last_purchase_date'] = pd.to_datetime(df['last_purchase_date'])
    df['avg_order_value'] = df['avg_order_value'].fillna(df['avg_order_value'].median())
    df['customer_age_days'] = (pd.Timestamp('2026-07-01') - df['signup_date']).dt.days
    df['days_since_last_purchase'] = (pd.Timestamp('2026-07-01') - df['last_purchase_date']).dt.days
    df['estimated_clv'] = (df['total_orders'] * df['avg_order_value']).round(2)
    df['orders_per_month'] = (df['total_orders'] / (df['customer_age_days'] / 30)).round(2)
    return df

def train_churn_model(df):
    features = ['total_orders','avg_order_value','website_visits','support_tickets','email_open_rate','customer_age_days','days_since_last_purchase','estimated_clv','orders_per_month']
    X = df[features]
    y = df['churned']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=42, stratify=y)
    model = Pipeline([('scale', StandardScaler()), ('clf', LogisticRegression(max_iter=1000))])
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    prob = model.predict_proba(X_test)[:,1]
    report = classification_report(y_test, pred)
    auc = roc_auc_score(y_test, prob)
    return model, report, auc, features

def create_outputs(df, model, report, auc, features):
    df['churn_probability'] = model.predict_proba(df[features])[:,1].round(3)
    df['risk_bucket'] = pd.cut(df['churn_probability'], bins=[0,.35,.65,1], labels=['Low','Medium','High'])
    df[['customer_id','value_segment','estimated_clv','churn_probability','risk_bucket']].to_csv(OUT/'customer_churn_scores.csv', index=False)
    summary = df.groupby(['value_segment','risk_bucket'], observed=True).agg(
        customers=('customer_id','count'), avg_clv=('estimated_clv','mean'), avg_churn_probability=('churn_probability','mean')
    ).round(2).reset_index()
    summary.to_csv(OUT/'segment_summary.csv', index=False)
    with open(OUT/'model_report.txt','w') as f:
        f.write(f'ROC AUC: {auc:.3f}\n\n')
        f.write(report)
    print('Saved outputs to', OUT)

if __name__ == '__main__':
    df = load_and_clean()
    model, report, auc, features = train_churn_model(df)
    create_outputs(df, model, report, auc, features)
