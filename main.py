"""
Proyecto de análisis de datos - AquaLimpia S. A.

Ejecutar desde la raíz del proyecto:
    python main.py
"""

from pathlib import Path

import pandas as pd

from src.data_utils import cargar_dataset, preparar_metricas, crear_salidas_por_area
from src.quality_utils import evaluar_calidad_datos, detectar_outliers_zscore, correlaciones_relevantes
from src.viz_utils import crear_dashboard_html


RUTA_DATASET = Path("data/raw/dataset_set_A_aguas_residuales.xlsx")
RUTA_PROCESADO = Path("data/processed/dataset_procesado.csv")


def generar_resumen_por_planta(df: pd.DataFrame) -> pd.DataFrame:
    """Resume desempeño operacional y ambiental por planta."""
    resumen = (
        df.groupby("planta", observed=True)
        .agg(
            registros=("planta", "size"),
            caudal_promedio_m3_d=("caudal_entrada_m3_d", "mean"),
            dbo_entrada_prom_mg_L=("DBO_entrada_mg_L", "mean"),
            dbo_salida_prom_mg_L=("DBO_salida_mg_L", "mean"),
            eficiencia_dbo_prom_pct=("eficiencia_DBO_pct", "mean"),
            cumplimiento_prom_pct=("cumplimiento_norma", "mean"),
            energia_prom_kWh=("energia_aeracion_kWh", "mean"),
            lodos_prom_kg_d=("lodos_generados_kg_d", "mean"),
        )
        .reset_index()
    )

    resumen["cumplimiento_prom_pct"] = resumen["cumplimiento_prom_pct"] * 100
    columnas_redondear = resumen.select_dtypes(include="number").columns
    resumen[columnas_redondear] = resumen[columnas_redondear].round(2)

    return resumen


def main() -> None:
    """Orquesta el flujo completo del proyecto analítico."""
    Path("outputs").mkdir(exist_ok=True)
    Path("data/processed").mkdir(parents=True, exist_ok=True)

    print("1) Cargando dataset...")
    df = cargar_dataset(str(RUTA_DATASET))

    print("2) Preparando métricas derivadas...")
    df = preparar_metricas(df)

    print("3) Evaluando calidad de datos...")
    calidad = evaluar_calidad_datos(df)

    columnas_numericas = [
        "caudal_entrada_m3_d",
        "DBO_entrada_mg_L",
        "SST_entrada_mg_L",
        "pH_entrada",
        "energia_aeracion_kWh",
        "lodos_generados_kg_d",
        "DBO_salida_mg_L",
        "eficiencia_DBO_pct",
        "energia_por_m3",
    ]

    outliers = detectar_outliers_zscore(df, columnas_numericas, umbral=3.0)
    correlaciones = correlaciones_relevantes(df)

    print("4) Generando resúmenes y archivos de salida...")
    resumen_planta = generar_resumen_por_planta(df)
    rutas_areas = crear_salidas_por_area(df)

    RUTA_PROCESADO.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RUTA_PROCESADO, index=False, encoding="utf-8-sig")

    resumen_planta.to_csv("outputs/resumen_por_planta.csv", index=False, encoding="utf-8-sig")
    calidad.to_csv("outputs/calidad_datos.csv", index=False, encoding="utf-8-sig")
    outliers.to_csv("outputs/outliers_zscore.csv", index=False, encoding="utf-8-sig")
    correlaciones.to_csv("outputs/correlaciones.csv", index=False, encoding="utf-8-sig")

    print("5) Construyendo dashboard exploratorio HTML...")
    dashboard = crear_dashboard_html(df)

    print("\nProceso completado ✅")
    print(f"Dataset procesado: {RUTA_PROCESADO}")
    print(f"Dashboard: {dashboard}")
    print("Archivos por área:")
    for nombre, ruta in rutas_areas.items():
        print(f" - {nombre}: {ruta}")


if __name__ == "__main__":
    main()
