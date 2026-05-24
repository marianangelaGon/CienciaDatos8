"""
Funciones para evaluación de calidad de datos.
"""

import numpy as np
import pandas as pd
from scipy import stats


def evaluar_calidad_datos(df: pd.DataFrame) -> pd.DataFrame:
    """Entrega un resumen por columna: tipo, nulos, duplicados y valores únicos."""
    resumen = pd.DataFrame({
        "columna": df.columns,
        "tipo_dato": [str(df[col].dtype) for col in df.columns],
        "nulos": [int(df[col].isna().sum()) for col in df.columns],
        "nulos_pct": [round(df[col].isna().mean() * 100, 2) for col in df.columns],
        "valores_unicos": [int(df[col].nunique(dropna=True)) for col in df.columns],
    })

    resumen["duplicados_dataset"] = int(df.duplicated().sum())
    return resumen


def detectar_outliers_zscore(df: pd.DataFrame, columnas: list, umbral: float = 3.0) -> pd.DataFrame:
    """
    Detecta outliers usando z-score absoluto.

    Se utiliza scipy.stats.zscore para cumplir con el uso de librerías
    adicionales y mantener una regla estadística reproducible.
    """
    registros = []

    for col in columnas:
        serie = df[col].dropna()
        if serie.empty or serie.std() == 0:
            continue

        z = np.abs(stats.zscore(serie))
        indices_outliers = serie.index[z > umbral]

        for idx in indices_outliers:
            posicion = list(serie.index).index(idx)
            registros.append({
                "indice": int(idx),
                "columna": col,
                "valor": float(df.loc[idx, col]),
                "zscore_abs": float(z[posicion]),
            })

    return pd.DataFrame(registros)


def correlaciones_relevantes(df: pd.DataFrame) -> pd.DataFrame:
    """Calcula correlaciones de Pearson contra DBO de salida y eficiencia."""
    pares = [
        ("caudal_entrada_m3_d", "DBO_salida_mg_L"),
        ("DBO_entrada_mg_L", "DBO_salida_mg_L"),
        ("SST_entrada_mg_L", "DBO_salida_mg_L"),
        ("energia_aeracion_kWh", "DBO_salida_mg_L"),
        ("lodos_generados_kg_d", "DBO_salida_mg_L"),
        ("caudal_entrada_m3_d", "eficiencia_DBO_pct"),
        ("energia_aeracion_kWh", "eficiencia_DBO_pct"),
    ]

    filas = []
    for x, y in pares:
        datos = df[[x, y]].dropna()
        if len(datos) < 3:
            continue

        r, p_value = stats.pearsonr(datos[x], datos[y])
        filas.append({
            "variable_x": x,
            "variable_y": y,
            "pearson_r": round(float(r), 4),
            "p_value": round(float(p_value), 6),
            "interpretacion": interpretar_correlacion(r),
        })

    return pd.DataFrame(filas)


def interpretar_correlacion(r: float) -> str:
    """Interpreta la fuerza aproximada de una correlación de Pearson."""
    abs_r = abs(r)
    if abs_r >= 0.70:
        fuerza = "fuerte"
    elif abs_r >= 0.40:
        fuerza = "moderada"
    elif abs_r >= 0.20:
        fuerza = "débil"
    else:
        fuerza = "muy débil"

    sentido = "positiva" if r >= 0 else "negativa"
    return f"{fuerza} {sentido}"
