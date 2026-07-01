import pandas as pd
import streamlit as st
from pathlib import Path


METRICS_FILE = Path("metrics/agent_metrics.csv")
LOG_FILE = Path("logs/agent_logs.jsonl")


st.set_page_config(
    page_title="Dashboard Observabilidad ANDAV TI",
    layout="wide"
)


st.title("Dashboard de Observabilidad - Agente ANDAV TI")
st.write("Visualización de métricas, trazabilidad y desempeño del agente funcional.")


if not METRICS_FILE.exists():
    st.warning("No existe archivo de métricas. Ejecuta primero: python -m src.run_observability_tests")
    st.stop()


df = pd.read_csv(METRICS_FILE)

st.subheader("Resumen general")

total_tests = len(df)
success_rate = round((df["success"].sum() / total_tests) * 100, 2) if total_tests > 0 else 0
avg_latency = round(df["latency_seconds"].mean(), 2)
error_count = df["error"].fillna("").astype(str).str.len().gt(0).sum()
precision_rate = round((df["precision_match"].sum() / total_tests) * 100, 2) if total_tests > 0 else 0
avg_memory = round(df["memory_usage_mb"].mean(), 2)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total pruebas", total_tests)
col2.metric("Éxito", f"{success_rate}%")
col3.metric("Precisión estimada", f"{precision_rate}%")
col4.metric("Latencia promedio", f"{avg_latency}s")
col5.metric("Memoria promedio", f"{avg_memory} MB")


st.subheader("Latencia por ticket")
st.bar_chart(df.set_index("ticket")["latency_seconds"])


st.subheader("Distribución de prioridades detectadas")
priority_counts = df["detected_priority"].value_counts()
st.bar_chart(priority_counts)


st.subheader("Escalamiento detectado")
escalation_counts = df["detected_escalation"].value_counts()
st.bar_chart(escalation_counts)


st.subheader("Consistencia por grupo de prueba")

consistency_df = (
    df.groupby("consistency_group")["detected_priority"]
    .nunique()
    .reset_index()
)

consistency_df["consistency_status"] = consistency_df["detected_priority"].apply(
    lambda x: "Consistente" if x == 1 else "Variable"
)

st.dataframe(consistency_df, use_container_width=True)


st.subheader("Detalle de métricas")
st.dataframe(df, use_container_width=True)


st.subheader("Análisis automático")

high_latency = df[df["latency_seconds"] > df["latency_seconds"].mean()]
errors = df[df["success"] == False]
inconsistent = consistency_df[consistency_df["consistency_status"] == "Variable"]

if len(high_latency) > 0:
    st.info("Se detectaron tickets con latencia sobre el promedio. Se recomienda revisar complejidad del prompt o cantidad de contexto recuperado.")

if len(errors) > 0:
    st.error("Se detectaron errores durante la ejecución. Se recomienda revisar logs técnicos.")

if len(inconsistent) > 0:
    st.warning("Se detectaron grupos con variación de prioridad. Se recomienda ajustar reglas de clasificación.")

if len(high_latency) == 0 and len(errors) == 0 and len(inconsistent) == 0:
    st.success("No se detectaron anomalías críticas en las pruebas realizadas.")


st.subheader("Logs de ejecución")

if LOG_FILE.exists():
    logs = LOG_FILE.read_text(encoding="utf-8").splitlines()
    st.text_area("Eventos registrados", "\n".join(logs[-20:]), height=300)
else:
    st.info("No hay logs disponibles.")