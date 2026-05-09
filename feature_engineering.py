import pandas as pd

def create_features(df):
    df = df.copy()

    df["rolling_mean"] = df["value"].rolling(window=5).mean()
    df["rolling_std"] = df["value"].rolling(window=5).std()
    df["tenure_bucket"] = pd.cut(df["tenure"], bins=[0, 12, 24, 60, 100], labels=[0,1,2,3]).astype(int)
    
    df["deviation"] = df["value"] - df["rolling_mean"]
    df["rate_of_change"] = df["value"].diff()

    # telecom-specific features
    df["charge_per_tenure"] = df["value"] / (df["tenure"] + 1)
    df["avg_spend"] = df["total_charges"] / (df["tenure"] + 1)

    df = df.fillna(0)

    return df