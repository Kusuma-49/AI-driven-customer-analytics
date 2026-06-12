import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Recommendations",
    page_icon="🎯",
    layout="wide"
)

# ==========================================
# LOAD DATA
# ==========================================

try:
    df = pd.read_csv(
        "database/customer_segmented.csv"
    )
except:
    st.error(
        "Run train_models.py first."
    )
    st.stop()

# ==========================================
# TITLE
# ==========================================

st.markdown("""
<h1 style='text-align:center;color:#00D4FF'>
🎯 AI Recommendation Engine
</h1>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# SEGMENT SELECTION
# ==========================================

segment = st.selectbox(
    "Select Customer Segment",
    sorted(df["Segment"].unique())
)

segment_df = df[
    df["Segment"] == segment
]

# ==========================================
# KPI
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Customers",
        len(segment_df)
    )

with col2:

    st.metric(
        "Revenue",
        f"${segment_df['TotalSpent'].sum():,.0f}"
    )

with col3:

    st.metric(
        "Avg Spending",
        round(
            segment_df["SpendingScore"].mean(),
            2
        )
    )

# ==========================================
# RECOMMENDATIONS
# ==========================================

st.subheader(
    "Recommended Actions"
)

if segment == "High Value":

    st.success("""
    Premium Customer Strategy

    • VIP Membership

    • Premium Products

    • Loyalty Rewards

    • Exclusive Discounts

    • Priority Support

    • Early Product Access
    """)

elif segment == "Medium Value":

    st.warning("""
    Growth Strategy

    • Upselling Campaigns

    • Product Bundles

    • Personalized Offers

    • Seasonal Promotions

    • Subscription Plans
    """)

else:

    st.info("""
    Engagement Strategy

    • Discount Coupons

    • Awareness Campaigns

    • Retention Programs

    • Referral Benefits

    • Free Trials
    """)

# ==========================================
# SPENDING ANALYSIS
# ==========================================

st.subheader(
    "Customer Spending Analysis"
)

fig = px.histogram(
    segment_df,
    x="SpendingScore",
    title="Spending Score Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# INCOME ANALYSIS
# ==========================================

st.subheader(
    "Income Analysis"
)

fig = px.box(
    segment_df,
    y="Income",
    title="Income Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# AGE ANALYSIS
# ==========================================

st.subheader(
    "Age Analysis"
)

fig = px.histogram(
    segment_df,
    x="Age",
    title="Age Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# TOP CUSTOMERS
# ==========================================

st.subheader(
    "Top Revenue Customers"
)

top_customers = (
    segment_df
    .sort_values(
        by="TotalSpent",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    top_customers,
    use_container_width=True
)

# ==========================================
# REVENUE OPPORTUNITY
# ==========================================

st.subheader(
    "Revenue Opportunity"
)

revenue_data = (
    segment_df
    .groupby("Age")
    ["TotalSpent"]
    .sum()
    .reset_index()
)

fig = px.line(
    revenue_data,
    x="Age",
    y="TotalSpent",
    markers=True,
    title="Revenue Opportunity by Age"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# CUSTOMER VALUE
# ==========================================

st.subheader(
    "Customer Value Matrix"
)

fig = px.scatter(
    segment_df,
    x="Income",
    y="SpendingScore",
    size="TotalSpent",
    color="Churn",
    title="Customer Value Analysis"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# CROSS SELL
# ==========================================

st.subheader(
    "Cross Sell Opportunities"
)

cross_sell = pd.DataFrame({

    "Opportunity": [
        "Premium Membership",
        "Insurance",
        "Accessories",
        "Subscriptions",
        "Service Plans"
    ],

    "Potential": [
        90,
        75,
        65,
        85,
        70
    ]
})

fig = px.bar(
    cross_sell,
    x="Opportunity",
    y="Potential",
    title="Cross Sell Potential"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# RETENTION ANALYSIS
# ==========================================

st.subheader(
    "Retention Opportunity"
)

retention = pd.DataFrame({

    "Strategy": [
        "Loyalty Rewards",
        "Discount Coupons",
        "Premium Support",
        "Referral Program",
        "Special Offers"
    ],

    "Impact": [
        95,
        80,
        88,
        78,
        85
    ]
})

fig = px.bar(
    retention,
    x="Strategy",
    y="Impact",
    title="Retention Impact"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# AI INSIGHTS
# ==========================================

st.markdown("""
<div style="
background:rgba(255,255,255,0.08);
padding:20px;
border-radius:15px;
font-size:18px;
">

🤖 AI Recommendation Insights

• High Value customers respond best to premium services.

• Medium Value customers show strong upsell potential.

• Low Value customers require engagement campaigns.

• Loyalty rewards significantly improve retention.

• Personalized recommendations increase revenue.

• Cross-selling can increase revenue by 15–25%.

</div>
""",
unsafe_allow_html=True)

# ==========================================
# EXPORT DATA
# ==========================================

st.download_button(
    label="Download Segment Customers",
    data=segment_df.to_csv(index=False),
    file_name=f"{segment}_customers.csv",
    mime="text/csv"
)

st.success(
    "Recommendation Engine Loaded Successfully"
)