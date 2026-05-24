"""
Funciones de visualización para el dashboard exploratorio.
"""

from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def crear_dashboard_html(df: pd.DataFrame, ruta_salida: str = "outputs/dashboard/dashboard_exploratorio.html") -> Path:
    """
    Genera un dashboard HTML autocontenido con gráficos exploratorios.

    El archivo puede abrirse directamente en el navegador y también subirse
    al repositorio GitHub como evidencia del dashboard.
    """
    ruta = Path(ruta_salida)
    ruta.parent.mkdir(parents=True, exist_ok=True)

    por_planta = (
        df.groupby("planta", observed=True)
        .agg(
            registros=("planta", "size"),
            cumplimiento_pct=("cumplimiento_norma", "mean"),
            dbo_salida_prom=("DBO_salida_mg_L", "mean"),
            eficiencia_prom=("eficiencia_DBO_pct", "mean"),
            energia_prom=("energia_aeracion_kWh", "mean"),
        )
        .reset_index()
    )
    por_planta["cumplimiento_pct"] = por_planta["cumplimiento_pct"] * 100

    temporal = (
        df.sort_values("fecha_registro")
        .groupby(["fecha_registro", "planta"], observed=True)
        .agg(
            dbo_salida_prom=("DBO_salida_mg_L", "mean"),
            eficiencia_prom=("eficiencia_DBO_pct", "mean"),
            cumplimiento_pct=("cumplimiento_norma", "mean"),
        )
        .reset_index()
    )
    temporal["cumplimiento_pct"] = temporal["cumplimiento_pct"] * 100

    fig_kpi = make_subplots(
        rows=1,
        cols=4,
        specs=[[{"type": "indicator"}, {"type": "indicator"}, {"type": "indicator"}, {"type": "indicator"}]],
        subplot_titles=("Registros", "Cumplimiento", "DBO salida prom.", "Eficiencia DBO prom."),
    )

    fig_kpi.add_trace(go.Indicator(mode="number", value=len(df), number={"suffix": ""}), row=1, col=1)
    fig_kpi.add_trace(go.Indicator(mode="number", value=df["cumplimiento_norma"].mean() * 100, number={"suffix": "%", "valueformat": ".1f"}), row=1, col=2)
    fig_kpi.add_trace(go.Indicator(mode="number", value=df["DBO_salida_mg_L"].mean(), number={"suffix": " mg/L", "valueformat": ".1f"}), row=1, col=3)
    fig_kpi.add_trace(go.Indicator(mode="number", value=df["eficiencia_DBO_pct"].mean(), number={"suffix": "%", "valueformat": ".1f"}), row=1, col=4)
    fig_kpi.update_layout(height=280, title_text="Resumen general AquaLimpia S. A.")

    fig_cumplimiento = px.bar(
        por_planta,
        x="planta",
        y="cumplimiento_pct",
        text=por_planta["cumplimiento_pct"].round(1),
        title="Porcentaje de cumplimiento normativo por planta",
        labels={"planta": "Planta", "cumplimiento_pct": "Cumplimiento (%)"},
    )

    fig_dbo = px.box(
        df,
        x="planta",
        y="DBO_salida_mg_L",
        color="estado_cumplimiento",
        title="Distribución de DBO de salida por planta",
        labels={
            "planta": "Planta",
            "DBO_salida_mg_L": "DBO salida (mg/L)",
            "estado_cumplimiento": "Estado",
        },
    )

    fig_temporal = px.line(
        temporal,
        x="fecha_registro",
        y="dbo_salida_prom",
        color="planta",
        markers=True,
        title="Tendencia temporal de DBO de salida promedio",
        labels={
            "fecha_registro": "Fecha",
            "dbo_salida_prom": "DBO salida promedio (mg/L)",
            "planta": "Planta",
        },
    )

    fig_scatter = px.scatter(
        df,
        x="caudal_entrada_m3_d",
        y="DBO_salida_mg_L",
        color="planta",
        size="energia_aeracion_kWh",
        hover_data=["fecha_registro", "DBO_entrada_mg_L", "eficiencia_DBO_pct", "estado_cumplimiento"],
        title="Relación entre caudal de entrada, DBO de salida y energía de aireación",
        labels={
            "caudal_entrada_m3_d": "Caudal entrada (m³/d)",
            "DBO_salida_mg_L": "DBO salida (mg/L)",
            "energia_aeracion_kWh": "Energía aireación (kWh)",
        },
    )

    fig_energia = px.scatter(
        df,
        x="energia_por_m3",
        y="eficiencia_DBO_pct",
        color="planta",
        symbol="estado_cumplimiento",
        title="Eficiencia de remoción versus intensidad energética",
        labels={
            "energia_por_m3": "Energía por m³",
            "eficiencia_DBO_pct": "Eficiencia DBO (%)",
        },
    )

    html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <title>Dashboard AquaLimpia S. A.</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 30px;
            background: #f7f9fb;
            color: #222;
        }}
        h1, h2 {{
            color: #064e72;
        }}
        .card {{
            background: white;
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 24px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        }}
        .note {{
            background: #e8f4fb;
            border-left: 5px solid #0ea5e9;
            padding: 12px 16px;
            border-radius: 8px;
        }}
    </style>
</head>
<body>
    <h1>Dashboard exploratorio - AquaLimpia S. A.</h1>
    <p class="note">
        Dashboard generado automáticamente desde el dataset oficial.
        Su objetivo es apoyar el análisis de desempeño de plantas,
        cumplimiento normativo y eficiencia operacional.
    </p>
    <div class="card">{fig_kpi.to_html(full_html=False, include_plotlyjs="cdn")}</div>
    <div class="card">{fig_cumplimiento.to_html(full_html=False, include_plotlyjs=False)}</div>
    <div class="card">{fig_dbo.to_html(full_html=False, include_plotlyjs=False)}</div>
    <div class="card">{fig_temporal.to_html(full_html=False, include_plotlyjs=False)}</div>
    <div class="card">{fig_scatter.to_html(full_html=False, include_plotlyjs=False)}</div>
    <div class="card">{fig_energia.to_html(full_html=False, include_plotlyjs=False)}</div>
</body>
</html>
"""

    ruta.write_text(html, encoding="utf-8")
    return ruta
