import pandas as pd
import numpy as np
import joblib
import os

from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    mean_absolute_error,
    r2_score
)

# ==========================================
# CREATE MODELS DIRECTORY
# ==========================================

os.makedirs("models", exist_ok=True)

# ==========================================
# LOAD DATA
# ==========================================

print("\nLoading Dataset...")

df = pd.read_csv(
    "database/customer_data.csv"
)

print("Dataset Loaded Successfully")
print("Records:", len(df))

# ==========================================
# LABEL ENCODING
# ==========================================

label_encoders = {}

categorical_cols = [
    "Gender",
    "City",
    "Occupation",
    "MaritalStatus"
]

for col in categorical_cols:

    encoder = LabelEncoder()

    df[col] = encoder.fit_transform(
        df[col]
    )

    label_encoders[col] = encoder

# Save encoders

joblib.dump(
    label_encoders,
    "models/encoders.pkl"
)

# ==========================================
# FEATURES
# ==========================================

features = [
    "Gender",
    "Age",
    "City",
    "Occupation",
    "MaritalStatus",
    "Income",
    "SpendingScore",
    "Tenure",
    "WebsiteVisits",
    "SatisfactionScore"
]

X = df[features]

# ==========================================
# STANDARD SCALER
# ==========================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

joblib.dump(
    scaler,
    "models/scaler.pkl"
)

print("Scaler Saved")

# ==========================================
# CUSTOMER SEGMENTATION
# ==========================================

print("\nTraining Segmentation Model...")

segment_model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

segment_model.fit(X_scaled)

joblib.dump(
    segment_model,
    "models/segment_model.pkl"
)

segments = segment_model.predict(
    X_scaled
)

segment_names = {
    0: "High Value",
    1: "Medium Value",
    2: "Low Value"
}

df["Segment"] = [
    segment_names[i]
    for i in segments
]

df.to_csv(
    "database/customer_segmented.csv",
    index=False
)

print("Segmentation Model Saved")

# ==========================================
# CHURN PREDICTION
# ==========================================

print("\nTraining Churn Model...")

y_churn = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y_churn,
    test_size=0.2,
    random_state=42
)

churn_model = RandomForestClassifier(
    n_estimators=300,
    random_state=42
)

churn_model.fit(
    X_train,
    y_train
)

predictions = churn_model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    predictions
)

joblib.dump(
    churn_model,
    "models/churn_model.pkl"
)

print("\nChurn Model Saved")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report")
print(
    classification_report(
        y_test,
        predictions
    )
)

# ==========================================
# REVENUE PREDICTION
# ==========================================

print("\nTraining Revenue Prediction Model...")

y_revenue = df["TotalSpent"]

X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(
    X_scaled,
    y_revenue,
    test_size=0.2,
    random_state=42
)

revenue_model = RandomForestRegressor(
    n_estimators=300,
    random_state=42
)

revenue_model.fit(
    X_train_r,
    y_train_r
)

revenue_predictions = revenue_model.predict(
    X_test_r
)

mae = mean_absolute_error(
    y_test_r,
    revenue_predictions
)

r2 = r2_score(
    y_test_r,
    revenue_predictions
)

joblib.dump(
    revenue_model,
    "models/revenue_model.pkl"
)

print("\nRevenue Model Saved")
print("MAE :", round(mae, 2))
print("R2 Score :", round(r2, 2))

# ==========================================
# FEATURE IMPORTANCE
# ==========================================

importance_df = pd.DataFrame({
    "Feature": features,
    "Importance": churn_model.feature_importances_
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

importance_df.to_csv(
    "models/feature_importance.csv",
    index=False
)

# ==========================================
# SAVE SUMMARY
# ==========================================

summary = {
    "Total_Customers": len(df),
    "Accuracy": accuracy,
    "MAE": mae,
    "R2": r2
}

summary_df = pd.DataFrame(
    [summary]
)

summary_df.to_csv(
    "models/model_summary.csv",
    index=False
)

# ==========================================
# FINISHED
# ==========================================

print("\n" + "=" * 60)
print("ALL MODELS TRAINED SUCCESSFULLY")
print("=" * 60)

print("\nSaved Files:")

print("models/scaler.pkl")
print("models/encoders.pkl")
print("models/segment_model.pkl")
print("models/churn_model.pkl")
print("models/revenue_model.pkl")
print("models/feature_importance.csv")
print("models/model_summary.csv")
print("database/customer_segmented.csv")

print("\nProject Ready For Dashboard")