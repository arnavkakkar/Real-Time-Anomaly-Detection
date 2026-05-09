from sklearn.ensemble import IsolationForest

model = IsolationForest(contamination=0.03, random_state=42)

def train_model(df):
    features = df[[
        "value",
        "rolling_mean",
        "rolling_std",
        "deviation",
        "rate_of_change",
        "charge_per_tenure",
        "avg_spend"
    ]]
    model.fit(features)

def predict(df):
    features = df[[
        "value",
        "rolling_mean",
        "rolling_std",
        "deviation",
        "rate_of_change",
        "charge_per_tenure",
        "avg_spend"
    ]]

    df["anomaly"] = model.predict(features)
    df["score"] = model.decision_function(features)

    return df