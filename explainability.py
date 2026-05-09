def explain(row):
    reasons = []

    if row.get("anomaly") == -1:
        reasons.append("Flagged by Isolation Forest")

    if row.get("value", 0) > 90:
        reasons.append("High monthly charges")

    if row.get("tenure", 0) < 2:
        reasons.append("New customer risk")

    if row.get("avg_spend", 0) > 100:
        reasons.append("High spending pattern")

    return " | ".join(reasons) if reasons else "Normal behavior"