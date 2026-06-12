import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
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
    df = pd.read_csv(
        "database/customer_data.csv"
    )

# ==========================================
# TITLE
# ==========================================

st.markdown("""
<h1 style='text-align:center;color:#00D4FF'>
📊 Executive Dashboard
</h1>
""", unsafe_allow_html=True)

# ==========================================
# KPIs
# ==========================================

customers = len(df)

revenue = df["TotalSpent"].sum()

avg_income = round(
    df["Income"].mean(),
    2
)

churn_rate = round(
    (df["Churn"].sum()/len(df))*100,
    2
)

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Customers",
    customers
)

c2.metric(
    "Revenue",
    f"${revenue:,.0f}"
)

c3.metric(
    "Avg Income",
    f"${avg_income:,.0f}"
)

c4.metric(
    "Churn %",
    f"{churn_rate}%"
)

st.markdown("---")

# ==========================================
# CHART 1
# ==========================================

col1,col2 = st.columns(2)

with col1:

    fig = px.histogram(
        df,
        x="Income",
        nbins=30,
        title="Income Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.histogram(
        df,
        x="Age",
        nbins=20,
        title="Age Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# CHART 2
# ==========================================

col1,col2 = st.columns(2)

with col1:

    fig = px.scatter(
        df,
        x="Age",
        y="SpendingScore",
        size="Income",
        color="Churn",
        title="Age vs Spending Score"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.scatter(
        df,
        x="Income",
        y="TotalSpent",
        color="Churn",
        title="Income vs Total Spent"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# CHART 3
# ==========================================

col1,col2 = st.columns(2)

with col1:

    churn_df = (
        df.groupby("Churn")
        .size()
        .reset_index(name="Count")
    )

    fig = px.bar(
        churn_df,
        x="Churn",
        y="Count",
        title="Churn Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    if "Segment" in df.columns:

        fig = px.pie(
            df,
            names="Segment",
            title="Customer Segments"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ==========================================
# CHART 4
# ==========================================

col1,col2 = st.columns(2)

with col1:

    fig = px.box(
        df,
        y="Income",
        title="Income Box Plot"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.box(
        df,
        y="SpendingScore",
        title="Spending Score Box Plot"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# CHART 5
# ==========================================

col1,col2 = st.columns(2)

with col1:

    fig = px.scatter(
        df,
        x="WebsiteVisits",
        y="TotalSpent",
        color="Churn",
        title="Website Visits vs Spending"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.scatter(
        df,
        x="Tenure",
        y="Income",
        color="Churn",
        title="Tenure vs Income"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# CHART 6
# ==========================================

col1,col2 = st.columns(2)

with col1:

    fig = px.histogram(
        df,
        x="WebsiteVisits",
        title="Website Visits Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.histogram(
        df,
        x="SatisfactionScore",
        title="Customer Satisfaction"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# REVENUE TREND
# ==========================================

st.subheader(
    "Revenue Trend"
)

revenue_df = (
    df.groupby("Age")["TotalSpent"]
    .sum()
    .reset_index()
)

fig = px.line(
    revenue_df,
    x="Age",
    y="TotalSpent",
    markers=True,
    title="Revenue By Age"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# SEGMENT REVENUE
# ==========================================

if "Segment" in df.columns:

    st.subheader(
        "Revenue By Segment"
    )

    seg_df = (
        df.groupby("Segment")
        ["TotalSpent"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        seg_df,
        x="Segment",
        y="TotalSpent",
        title="Segment Revenue"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# HEATMAP
# ==========================================

st.subheader(
    "Correlation Heatmap"
)

corr = df[
    [
        "Age",
        "Income",
        "SpendingScore",
        "Tenure",
        "WebsiteVisits",
        "SatisfactionScore",
        "TotalSpent"
    ]
].corr()

fig = ff.create_annotated_heatmap(
    z=corr.values,
    x=list(corr.columns),
    y=list(corr.index),
    annotation_text=round(
        corr,
        2
    ).values
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# GAUGE CHART
# ==========================================

st.subheader(
    "Customer Churn Risk"
)

fig = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=churn_rate,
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

# ==========================================
# TOP CUSTOMERS
# ==========================================

st.subheader(
    "Top Customers"
)

top_customers = (
    df.sort_values(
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

🤖 AI Insight

• High income customers generate most revenue.

• Customers with low satisfaction show higher churn.

• Spending score strongly influences revenue.

• Website visits positively correlate with spending.

</div>
""",
unsafe_allow_html=True)

st.success(
    "Dashboard Loaded Successfully"
)