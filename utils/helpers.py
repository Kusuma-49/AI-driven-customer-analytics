import joblib

def save_model(model, path):

    joblib.dump(
        model,
        path
    )

def load_model(path):

    return joblib.load(
        path
    )

def format_currency(value):

    return f"${value:,.2f}"