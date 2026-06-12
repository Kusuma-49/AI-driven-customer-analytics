import pandas as pd
import numpy as np
import random
import os

# ==========================================
# CREATE DATABASE FOLDER
# ==========================================

os.makedirs("database", exist_ok=True)

# ==========================================
# SETTINGS
# ==========================================

NUM_CUSTOMERS = 500

np.random.seed(42)
random.seed(42)

# ==========================================
# SAMPLE DATA
# ==========================================

cities = [
    "Hyderabad",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Delhi",
    "Pune",
    "Kolkata",
    "Visakhapatnam"
]

occupations = [
    "Engineer",
    "Doctor",
    "Teacher",
    "Business",
    "Student",
    "Manager",
    "Developer",
    "Analyst"
]

marital_status = [
    "Single",
    "Married"
]

genders = [
    "Male",
    "Female"
]

# ==========================================
# GENERATE DATA
# ==========================================

customers = []

for i in range(1, NUM_CUSTOMERS + 1):

    age = random.randint(18, 60)

    income = random.randint(20000, 120000)

    spending_score = random.randint(1, 100)

    tenure = random.randint(1, 12)

    visits = random.randint(1, 30)

    satisfaction = random.randint(1, 10)

    total_spent = random.randint(5000, 100000)

    city = random.choice(cities)

    occupation = random.choice(occupations)

    marital = random.choice(marital_status)

    gender = random.choice(genders)

    # Simple churn logic

    churn = 0

    if satisfaction < 4:
        churn = 1

    elif spending_score < 30:
        churn = 1

    elif visits < 5:
        churn = 1

    customers.append(
        [
            i,
            gender,
            age,
            city,
            occupation,
            marital,
            income,
            spending_score,
            tenure,
            visits,
            satisfaction,
            total_spent,
            churn
        ]
    )

# ==========================================
# DATAFRAME
# ==========================================

columns = [
    "CustomerID",
    "Gender",
    "Age",
    "City",
    "Occupation",
    "MaritalStatus",
    "Income",
    "SpendingScore",
    "Tenure",
    "WebsiteVisits",
    "SatisfactionScore",
    "TotalSpent",
    "Churn"
]

df = pd.DataFrame(
    customers,
    columns=columns
)

# ==========================================
# SAVE FILE
# ==========================================

df.to_csv(
    "database/customer_data.csv",
    index=False
)

# ==========================================
# SUMMARY
# ==========================================

print("=" * 50)
print("CUSTOMER DATASET GENERATED")
print("=" * 50)

print(f"Total Customers : {len(df)}")
print(f"Columns         : {len(df.columns)}")

print("\nDataset Saved To:")
print("database/customer_data.csv")

print("\nPreview:")
print(df.head())

print("\nGeneration Completed Successfully")
