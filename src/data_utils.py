"""
Utilidades de carga, limpieza y preparación del dataset de AquaLimpia S. A.

Este módulo se deja separado del script principal para cumplir con buenas prácticas:
reutilización de código, modularidad y trazabilidad del proceso analítico.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from joblib import Memory

CACHE_DIR = Path("outputs/cache")
memory = Memory(location=CACHE_DIR, verbose=0)

COLUMNAS_REQUERIDAS = [
    "fecha_registro",
    "planta",
    "caudal_entrada_m3_d",
    "DBO_entrada_mg_L",
    "SST_entrada_mg_L",
    "pH_entrada",
    "energia_aeracion_kWh",
    "lodos_generados_kg_d",
    "DBO_salida_mg_L",
    "cumplimiento_norma",
]


@memory.cache
def cargar_dataset(ruta_archivo: str) -> pd.DataFrame:
    """Carga el archivo Excel oficial y normaliza tipos de datos."""
    ruta = Path(ruta_archivo)
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    df = pd.read_excel(ruta)

    faltantes = [col for col in COLUMNAS_REQUERIDAS if col not in df.columns]
    if faltantes:
        raise ValueError(f"Faltan columnas obligatorias en el dataset: {faltantes}")

    df = df[COLUMNAS_REQUERIDAS].copy()
    df["fecha_registro"] = pd.to_datetime(df["fecha_registro"], errors="coerce")
    df["planta"] = df["planta"].astype("category")
    df["cumplimiento_norma"] = df["cumplimiento_norma"].astype(int)

    columnas_numericas = [
        "caudal_entrada_m3_d",
        "DBO_entrada_mg_L",
        "SST_entrada_mg_L",
        "pH_entrada",
        "energia_aeracion_kWh",
        "lodos_generados_kg_d",
        "DBO_salida_mg_L",
    ]

    for col in columnas_numericas:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


def preparar_metricas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrega variables derivadas relevantes para operación y gestión ambiental.

    - eficiencia_DBO_pct: porcentaje de remoción de DBO.
    - carga_DBO_entrada_kg_d: aproximación de carga orgánica diaria.
    - energia_por_m3: intensidad energética del tratamiento.
    - estado_cumplimiento: etiqueta legible para reportes.
    """
    df = df.copy()

    df["eficiencia_DBO_pct"] = np.where(
        df["DBO_entrada_mg_L"] > 0,
        ((df["DBO_entrada_mg_L"] - df["DBO_salida_mg_L"]) / df["DBO_entrada_mg_L"]) * 100,
        np.nan,
    )

    df["carga_DBO_entrada_kg_d"] = (
        df["DBO_entrada_mg_L"] * df["caudal_entrada_m3_d"] / 1000
    )

    df["energia_por_m3"] = np.where(
        df["caudal_entrada_m3_d"] > 0,
        df["energia_aeracion_kWh"] / df["caudal_entrada_m3_d"],
        np.nan,
    )

    df["estado_cumplimiento"] = np.where(
        df["cumplimiento_norma"] == 1,
        "Cumple",
        "No cumple",
    )

    df["alerta_operacional"] = np.where(
        (df["cumplimiento_norma"] == 0)
        | (df["eficiencia_DBO_pct"] < df["eficiencia_DBO_pct"].quantile(0.25))
        | (df["DBO_salida_mg_L"] > df["DBO_salida_mg_L"].quantile(0.75)),
        "Revisar",
        "Normal",
    )

    return df


def crear_salidas_por_area(df: pd.DataFrame, carpeta_salida: str = "outputs/areas") -> dict:
    """Genera archivos CSV y XLSX para Operaciones y Gestión Ambiental."""
    salida = Path(carpeta_salida)
    salida.mkdir(parents=True, exist_ok=True)

    operaciones = df[
        [
            "fecha_registro",
            "planta",
            "caudal_entrada_m3_d",
            "DBO_entrada_mg_L",
            "DBO_salida_mg_L",
            "eficiencia_DBO_pct",
            "energia_aeracion_kWh",
            "energia_por_m3",
            "lodos_generados_kg_d",
            "alerta_operacional",
        ]
    ].sort_values(["fecha_registro", "planta"])

    gestion_ambiental = df[
        [
            "fecha_registro",
            "planta",
            "DBO_salida_mg_L",
            "cumplimiento_norma",
            "estado_cumplimiento",
        ]
    ].sort_values(["fecha_registro", "planta"])

    rutas = {
        "operaciones_csv": salida / "area_operaciones.csv",
        "operaciones_xlsx": salida / "area_operaciones.xlsx",
        "gestion_ambiental_csv": salida / "area_gestion_ambiental.csv",
        "gestion_ambiental_xlsx": salida / "area_gestion_ambiental.xlsx",
    }

    operaciones.to_csv(rutas["operaciones_csv"], index=False, encoding="utf-8-sig")
    operaciones.to_excel(rutas["operaciones_xlsx"], index=False)

    gestion_ambiental.to_csv(rutas["gestion_ambiental_csv"], index=False, encoding="utf-8-sig")
    gestion_ambiental.to_excel(rutas["gestion_ambiental_xlsx"], index=False)

    return rutas
