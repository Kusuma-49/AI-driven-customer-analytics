import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go
import plotly.express as px

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Churn Prediction",
    page_icon="⚠️",
    layout="wide"
)

# ==========================================
# LOAD MODELS
# ==========================================

try:
    churn_model = joblib.load(
        "models/churn_model.pkl"
    )

    scaler = joblib.load(
        "models/scaler.pkl"
    )

    encoders = joblib.load(
        "models/encoders.pkl"
    )

except Exception as e:

    st.error(
        "Please run train_models.py first."
    )

    st.stop()

# ==========================================
# TITLE
# ==========================================

st.markdown("""
<h1 style='text-align:center;color:#00D4FF'>
⚠️ Customer Churn Prediction
</h1>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# INPUT FORM
# ==========================================

st.subheader(
    "Customer Information"
)

col1, col2 = st.columns(2)

with col1:

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    age = st.number_input(
        "Age",
        18,
        100,
        30
    )

    city = st.selectbox(
        "City",
        encoders["City"].classes_
    )

    occupation = st.selectbox(
        "Occupation",
        encoders["Occupation"].classes_
    )

    marital = st.selectbox(
        "Marital Status",
        encoders["MaritalStatus"].classes_
    )

with col2:

    income = st.number_input(
        "Income",
        10000,
        1000000,
        50000
    )

    spending = st.slider(
        "Spending Score",
        1,
        100,
        50
    )

    tenure = st.slider(
        "Tenure",
        1,
        15,
        5
    )

    visits = st.slider(
        "Website Visits",
        1,
        50,
        10
    )

    satisfaction = st.slider(
        "Satisfaction Score",
        1,
        10,
        7
    )

# ==========================================
# PREDICTION
# ==========================================

if st.button(
    "Predict Churn Risk"
):

    gender_encoded = (
        encoders["Gender"]
        .transform([gender])[0]
    )

    city_encoded = (
        encoders["City"]
        .transform([city])[0]
    )

    occupation_encoded = (
        encoders["Occupation"]
        .transform([occupation])[0]
    )

    marital_encoded = (
        encoders["MaritalStatus"]
        .transform([marital])[0]
    )

    data = np.array([[
        gender_encoded,
        age,
        city_encoded,
        occupation_encoded,
        marital_encoded,
        income,
        spending,
        tenure,
        visits,
        satisfaction
    ]])

    data_scaled = scaler.transform(
        data
    )

    prediction = churn_model.predict(
        data_scaled
    )[0]

    probability = (
        churn_model
        .predict_proba(data_scaled)[0][1]
    )

    st.markdown("---")

    # ======================================
    # RESULT
    # ======================================

    if prediction == 1:

        st.error(
            "⚠️ Customer Likely To Churn"
        )

    else:

        st.success(
            "✅ Customer Likely To Stay"
        )

    st.metric(
        "Churn Probability",
        f"{probability*100:.2f}%"
    )

    # ======================================
    # GAUGE CHART
    # ======================================

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=probability*100,
            title={
                "text":"Churn Risk"
            },
            gauge={
                "axis":{
                    "range":[0,100]
                }
            }
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ======================================
    # RISK LEVEL
    # ======================================

    if probability < 0.30:

        st.success(
            "🟢 Low Risk Customer"
        )

    elif probability < 0.70:

        st.warning(
            "🟠 Medium Risk Customer"
        )

    else:

        st.error(
            "🔴 High Risk Customer"
        )

    # ======================================
    # RECOMMENDATIONS
    # ======================================

    st.subheader(
        "Retention Recommendations"
    )

    if probability > 0.70:

        st.error("""
        • Offer special discounts

        • Personalized support

        • Loyalty rewards

        • Direct customer engagement
        """)

    elif probability > 0.30:

        st.warning("""
        • Monitor customer activity

        • Offer promotional campaigns

        • Improve customer satisfaction
        """)

    else:

        st.success("""
        • Continue current engagement

        • Reward loyal customers

        • Upsell premium products
        """)

# ==========================================
# FEATURE IMPORTANCE
# ==========================================

st.markdown("---")

st.subheader(
    "Important Factors Influencing Churn"
)

feature_names = [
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

importance_df = pd.DataFrame({

    "Feature": feature_names,

    "Importance":
    churn_model.feature_importances_

})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

fig = px.bar(
    importance_df,
    x="Feature",
    y="Importance",
    title="Feature Importance"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# INSIGHTS
# ==========================================

st.markdown("""
<div style="
background:rgba(255,255,255,0.08);
padding:20px;
border-radius:15px;
font-size:18px;
">

🤖 AI Churn Insights

• Low satisfaction customers are more likely to leave.

• Customers with fewer website visits have higher churn risk.

• Spending score strongly affects retention.

• High-value customers should receive loyalty rewards.

• Personalized engagement reduces churn significantly.

</div>
""",
unsafe_allow_html=True)

st.success(
    "Churn Prediction Module Ready"
)