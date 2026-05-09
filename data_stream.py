import pandas as pd
import time

def generate_data():
    df = pd.read_csv("data/telco_churn.csv")

    # ❗ 1. Fix TotalCharges
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.dropna()

    # ❗ 2. Convert label
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

    # ❗ 3. Drop useless column
    df = df.drop(columns=["customerID"])

    # ❗ 4. Encode categorical features
    categorical_cols = df.select_dtypes(include="object").columns
    df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

    # ❗ 5. Shuffle
    df = df.sample(frac=1).reset_index(drop=True)

    for _, row in df.iterrows():
        data = {
            "timestamp": pd.Timestamp.now(),
            "value": row["MonthlyCharges"],
            "tenure": row["tenure"],
            "total_charges": row["TotalCharges"],
            "Class": row["Churn"],

            # Optional extra features
            "num_services": row.filter(like="Service").sum()
        }
        yield data
        time.sleep(0.2)