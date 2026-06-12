import pandas as pd

def create_features(df):

    df["Income_Per_Age"] = (
        df["Income"] / df["Age"]
    )

    df["Revenue_Per_Visit"] = (
        df["TotalSpent"] /
        (df["WebsiteVisits"] + 1)
    )

    df["Customer_Value"] = (
        df["Income"] *
        df["SpendingScore"]
    )

    return df