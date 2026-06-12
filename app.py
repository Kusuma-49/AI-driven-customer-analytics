import streamlit as st
import pandas as pd
import os

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AI Driven Customer Analytics",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# LOAD CSS
# ==========================================

css_file = "static/style.css"

if os.path.exists(css_file):
    with open(css_file) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style='text-align:center'>
        <h1 style='color:#00D4FF;'>🤖 AI Analytics</h1>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.success("Customer Intelligence Platform")

    st.markdown("""
    ### Navigation

    📊 Dashboard

    👥 Segmentation

    ⚠️ Churn Prediction

    🎯 Recommendations

    📈 Analytics
    """)

    st.markdown("---")

    st.info(
        "Built using Streamlit, Machine Learning, and Plotly"
    )

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero-banner">

<h1>
🚀 AI Driven Customer Analytics Platform
</h1>

<p>
Customer Segmentation • Churn Prediction • Revenue Analytics
</p>

</div>
""", unsafe_allow_html=True)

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
# KPI SECTION
# ==========================================

total_customers = len(df)

avg_income = round(
    df["Income"].mean(),
    2
)

avg_spending = round(
    df["SpendingScore"].mean(),
    2
)

churn_rate = round(
    (df["Churn"].sum() / len(df)) * 100,
    2
)

total_revenue = round(
    df["TotalSpent"].sum(),
    2
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.markdown(f"""
    <div class="card">
        <div class="metric">
            {total_customers}
        </div>
        <div class="label">
            Customers
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown(f"""
    <div class="card">
        <div class="metric">
            ${int(total_revenue):,}
        </div>
        <div class="label">
            Revenue
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown(f"""
    <div class="card">
        <div class="metric">
            {avg_income}
        </div>
        <div class="label">
            Avg Income
        </div>
    </div>
    """, unsafe_allow_html=True)

with col4:

    st.markdown(f"""
    <div class="card">
        <div class="metric">
            {churn_rate}%
        </div>
        <div class="label">
            Churn Rate
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# PROJECT FEATURES
# ==========================================

st.markdown("""
<h2 style='color:#00D4FF'>
Project Features
</h2>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown("""
    <div class='feature-box'>
    👥 Customer Segmentation

    Identify High, Medium,
    and Low Value Customers
    </div>
    """, unsafe_allow_html=True)

with c2:

    st.markdown("""
    <div class='feature-box'>
    ⚠️ Churn Prediction

    Predict Customers
    Likely To Leave
    </div>
    """, unsafe_allow_html=True)

with c3:

    st.markdown("""
    <div class='feature-box'>
    🎯 Recommendations

    Personalized Product
    Suggestions
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# DATA OVERVIEW
# ==========================================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<h2 style='color:#00D4FF'>
Dataset Overview
</h2>
""", unsafe_allow_html=True)

st.dataframe(
    df.head(20),
    use_container_width=True
)

# ==========================================
# QUICK STATS
# ==========================================

st.markdown("""
<h2 style='color:#00D4FF'>
Quick Statistics
</h2>
""", unsafe_allow_html=True)

left, right = st.columns(2)

with left:

    st.info(f"""
    Total Customers : {len(df)}

    Average Age : {round(df['Age'].mean(),2)}

    Average Income : {round(df['Income'].mean(),2)}

    Average Spending Score : {round(df['SpendingScore'].mean(),2)}
    """)

with right:

    st.success(f"""
    Total Revenue : {df['TotalSpent'].sum():,.0f}

    Max Revenue : {df['TotalSpent'].max():,.0f}

    Average Revenue : {df['TotalSpent'].mean():,.0f}

    Churn Rate : {churn_rate}%
    """)

# ==========================================
# AI INSIGHTS
# ==========================================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="insight-box">

🤖 AI INSIGHT

Customers with high spending scores and
high satisfaction ratings contribute
the majority of revenue and have
significantly lower churn probability.

</div>
""", unsafe_allow_html=True)

# ==========================================
# PROJECT MODULES
# ==========================================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<h2 style='color:#00D4FF'>
Available Modules
</h2>
""", unsafe_allow_html=True)

modules = pd.DataFrame({

    "Module": [
        "Dashboard",
        "Segmentation",
        "Churn Prediction",
        "Recommendations",
        "Analytics"
    ],

    "Purpose": [
        "Business KPIs",
        "Customer Groups",
        "Customer Retention",
        "Product Suggestions",
        "Advanced Insights"
    ]
})

st.dataframe(
    modules,
    use_container_width=True
)

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<hr>

<center>

<h4 style='color:white;'>

AI Driven Customer Analytics Platform

Built Using Python • Streamlit • Plotly • Machine Learning

</h4>

</center>
""", unsafe_allow_html=True)