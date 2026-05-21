import pandas as pd

def extract(filepath):
    df = pd.read_csv(filepath)
    print(f"extracted {len(df)} rows and {len(df.columns)} columns")
    return df


