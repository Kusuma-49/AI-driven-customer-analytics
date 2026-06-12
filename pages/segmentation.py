import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="👥",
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
👥 Customer Segmentation Dashboard
</h1>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# SEGMENT COUNTS
# ==========================================

segment_counts = (
    df["Segment"]
    .value_counts()
    .reset_index()
)

segment_counts.columns = [
    "Segment",
    "Count"
]

col1, col2, col3 = st.columns(3)

try:

    high = len(
        df[df["Segment"] == "High Value"]
    )

    medium = len(
        df[df["Segment"] == "Medium Value"]
    )

    low = len(
        df[df["Segment"] == "Low Value"]
    )

except:

    high = medium = low = 0

with col1:
    st.metric(
        "High Value Customers",
        high
    )

with col2:
    st.metric(
        "Medium Value Customers",
        medium
    )

with col3:
    st.metric(
        "Low Value Customers",
        low
    )

# ==========================================
# PIE CHART
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.pie(
        segment_counts,
        names="Segment",
        values="Count",
        title="Customer Segments Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.bar(
        segment_counts,
        x="Segment",
        y="Count",
        title="Segment Count"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# SEGMENT REVENUE
# ==========================================

st.subheader(
    "Revenue Contribution by Segment"
)

segment_revenue = (
    df.groupby("Segment")
    ["TotalSpent"]
    .sum()
    .reset_index()
)

fig = px.bar(
    segment_revenue,
    x="Segment",
    y="TotalSpent",
    title="Revenue by Segment",
    text_auto=True
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# SEGMENT INCOME
# ==========================================

st.subheader(
    "Income Distribution by Segment"
)

fig = px.box(
    df,
    x="Segment",
    y="Income",
    color="Segment",
    title="Income Analysis"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# AGE VS SPENDING
# ==========================================

st.subheader(
    "Age vs Spending Score"
)

fig = px.scatter(
    df,
    x="Age",
    y="SpendingScore",
    color="Segment",
    size="Income",
    hover_data=["City"],
    title="Customer Clusters"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# TENURE ANALYSIS
# ==========================================

st.subheader(
    "Tenure Analysis"
)

fig = px.box(
    df,
    x="Segment",
    y="Tenure",
    color="Segment",
    title="Customer Tenure"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# SATISFACTION ANALYSIS
# ==========================================

st.subheader(
    "Customer Satisfaction"
)

fig = px.box(
    df,
    x="Segment",
    y="SatisfactionScore",
    color="Segment",
    title="Satisfaction by Segment"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# WEBSITE VISITS
# ==========================================

st.subheader(
    "Website Visits Analysis"
)

fig = px.histogram(
    df,
    x="WebsiteVisits",
    color="Segment",
    title="Website Visits by Segment"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# SEGMENT FILTER
# ==========================================

st.subheader(
    "Explore Customers"
)

selected_segment = st.selectbox(
    "Choose Segment",
    df["Segment"].unique()
)

filtered_df = df[
    df["Segment"] == selected_segment
]

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ==========================================
# TOP CUSTOMERS
# ==========================================

st.subheader(
    "Top Customers in Selected Segment"
)

top_customers = (
    filtered_df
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
# AI INSIGHTS
# ==========================================

st.markdown("""
<div style="
background:rgba(255,255,255,0.08);
padding:20px;
border-radius:15px;
font-size:18px;
">

🤖 AI Segment Insights

• High Value customers generate maximum revenue.

• Medium Value customers offer upselling opportunities.

• Low Value customers require engagement campaigns.

• Satisfaction score strongly impacts segment quality.

• Frequent website visitors are more likely to belong
to premium segments.

</div>
""",
unsafe_allow_html=True)

st.success(
    "Segmentation Analysis Completed"
)