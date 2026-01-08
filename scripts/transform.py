import pandas as pd

def transform_data(df):
    df = df.dropna()
    df["date"] = pd.to_datetime(df["date"])
    print("Data Transformed")
    return df
