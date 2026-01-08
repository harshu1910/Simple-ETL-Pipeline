from sqlalchemy import create_engine

def load_data(df):
    engine = create_engine("sqlite:///database.db")
    df.to_sql("sales_data", engine, if_exists="replace", index=False)
    print("Data Loaded into Database")
