def apply_rules(df):
    df = df.copy()

    df["rule_high_value"] = df["value"] > 90
    df["rule_low_tenure"] = df["tenure"] < 2
    df["rule_high_spend"] = df["avg_spend"] > 100

    # stricter combination for better precision
    df["final_anomaly"] = (
        (df["anomaly"] == -1) & (df["value"] > 60)
    ) | df["rule_high_value"] | df["rule_low_tenure"]

    return df