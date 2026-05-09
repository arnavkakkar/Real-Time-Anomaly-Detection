import streamlit as st
import pandas as pd

from data_stream import generate_data
from feature_engineering import create_features
from model import train_model, predict
from decision_engine import apply_rules
from explainability import explain
from evaluation import evaluate
import plotly.express as px

st.set_page_config(page_title="Anomaly Detection", layout="wide")

st.title("🚨 Real-Time Anomaly Detection System")

# initialize
stream = generate_data()
df = pd.DataFrame()

placeholder_chart = st.empty()
placeholder_table = st.empty()
placeholder_metrics = st.empty()

# run loop
for _ in range(100):

    new_data = next(stream)
    df = pd.concat([df, pd.DataFrame([new_data])])

    df = create_features(df)

    if len(df) > 20:
        train_model(df)
        df = predict(df)
        df = apply_rules(df)
        df["reason"] = df.apply(explain, axis=1)

    # 📈 chart
    chart_df = df.copy()
    fig = px.line(chart_df, x="timestamp", y="value", title="Live Data Stream")

    # highlight anomalies
    if "final_anomaly" in chart_df.columns:
        anomaly_points = chart_df[chart_df["final_anomaly"]]
        fig.add_scatter(
            x=anomaly_points["timestamp"],
            y=anomaly_points["value"],
            mode="markers",
            name="Anomalies",
            marker=dict(color="red", size=8)
        )
    placeholder_chart.plotly_chart(fig, use_container_width=True)

    # 🚨 anomalies
    if "final_anomaly" in df.columns:
        anomalies = df[df["final_anomaly"]]
    else:
        anomalies = pd.DataFrame()

    placeholder_table.write("### ⚠️ Detected Anomalies")

    if not anomalies.empty and all(col in anomalies.columns for col in ["timestamp", "value", "reason"]):
        placeholder_table.dataframe(
            anomalies[["timestamp", "value", "reason"]].tail(5)
        )
    else:
        placeholder_table.write("Waiting for anomalies...")

    # 📊 evaluation
    if "final_anomaly" in df.columns and len(df) > 30:
        precision, recall, f1 = evaluate(df)

        with placeholder_metrics.container():
            st.write("### 📊 Model Performance (Telecom Dataset - Real Labels)")
            st.caption("Metrics are computed using a rule-based proxy (value > 90) as ground truth for evaluation purposes.")

            col1, col2, col3 = st.columns(3)

            col1.metric("Precision", f"{precision:.2f}")
            col2.metric("Recall", f"{recall:.2f}")
            col3.metric("F1 Score", f"{f1:.2f}")