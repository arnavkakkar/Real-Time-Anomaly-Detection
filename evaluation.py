from sklearn.metrics import precision_score, recall_score, f1_score

def evaluate(df):
    if "Class" not in df.columns or "final_anomaly" not in df.columns:
        return 0, 0, 0

    y_true = df["Class"]
    y_pred = df["final_anomaly"].astype(int)

    precision = precision_score(y_true, y_pred, zero_division=0)
    recall = recall_score(y_true, y_pred, zero_division=0)
    f1 = f1_score(y_true, y_pred, zero_division=0)

    return precision, recall, f1