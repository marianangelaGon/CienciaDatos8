"""
Dashboard interactivo opcional en Streamlit.

Ejecutar desde la raíz del proyecto:
    streamlit run dashboard_streamlit.py
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_utils import cargar_dataset, preparar_metricas

st.set_page_config(
    page_title="AquaLimpia S. A. - Dashboard",
    layout="wide",
)

st.title("Dashboard exploratorio - AquaLimpia S. A.")
st.caption("Análisis de desempeño de plantas de tratamiento de aguas residuales.")

df = preparar_metricas(cargar_dataset("data/raw/dataset_set_A_aguas_residuales.xlsx"))

plantas = st.sidebar.multiselect(
    "Filtrar por planta",
    options=sorted(df["planta"].astype(str).unique()),
    default=sorted(df["planta"].astype(str).unique()),
)

estados = st.sidebar.multiselect(
    "Filtrar por cumplimiento",
    options=sorted(df["estado_cumplimiento"].unique()),
    default=sorted(df["estado_cumplimiento"].unique()),
)

df_f = df[
    df["planta"].astype(str).isin(plantas)
    & df["estado_cumplimiento"].isin(estados)
].copy()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Registros", f"{len(df_f):,}")
col2.metric("Cumplimiento", f"{df_f['cumplimiento_norma'].mean() * 100:.1f}%")
col3.metric("DBO salida prom.", f"{df_f['DBO_salida_mg_L'].mean():.1f} mg/L")
col4.metric("Eficiencia DBO prom.", f"{df_f['eficiencia_DBO_pct'].mean():.1f}%")

st.subheader("Cumplimiento por planta")
resumen = (
    df_f.groupby("planta", observed=True)
    .agg(cumplimiento_pct=("cumplimiento_norma", "mean"))
    .reset_index()
)
resumen["cumplimiento_pct"] = resumen["cumplimiento_pct"] * 100

st.plotly_chart(
    px.bar(
        resumen,
        x="planta",
        y="cumplimiento_pct",
        text=resumen["cumplimiento_pct"].round(1),
        labels={"planta": "Planta", "cumplimiento_pct": "Cumplimiento (%)"},
    ),
    use_container_width=True,
)

st.subheader("DBO de salida por planta")
st.plotly_chart(
    px.box(
        df_f,
        x="planta",
        y="DBO_salida_mg_L",
        color="estado_cumplimiento",
        labels={"DBO_salida_mg_L": "DBO salida (mg/L)", "planta": "Planta"},
    ),
    use_container_width=True,
)

st.subheader("Tendencia temporal")
temporal = (
    df_f.sort_values("fecha_registro")
    .groupby(["fecha_registro", "planta"], observed=True)
    .agg(dbo_salida_prom=("DBO_salida_mg_L", "mean"))
    .reset_index()
)
st.plotly_chart(
    px.line(
        temporal,
        x="fecha_registro",
        y="dbo_salida_prom",
        color="planta",
        markers=True,
        labels={"fecha_registro": "Fecha", "dbo_salida_prom": "DBO salida promedio"},
    ),
    use_container_width=True,
)

st.subheader("Datos filtrados")
st.dataframe(df_f, use_container_width=True)
