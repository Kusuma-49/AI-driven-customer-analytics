import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)

def clean_data(df):

    df = df.drop_duplicates()

    df = df.fillna(method="ffill")

    return df

def preprocess_dataset(file_path):

    df = load_data(file_path)

    df = clean_data(df)

    return df