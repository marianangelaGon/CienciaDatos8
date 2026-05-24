# Proyecto de Ciencia de Datos: AquaLimpia S. A.

## 1. Objetivo

Analizar el desempeño de plantas de tratamiento de aguas residuales mediante un flujo reproducible en Python, generando indicadores operacionales y ambientales que apoyen la toma de decisiones de AquaLimpia S. A.

## 2. Preguntas de análisis

- ¿Qué plantas presentan menor nivel de cumplimiento normativo?
- ¿Cómo se comporta la DBO de salida entre plantas y fechas?
- ¿Qué relación existe entre caudal de entrada, carga contaminante, energía de aireación y eficiencia del tratamiento?
- ¿Qué registros deberían revisarse como alerta operacional?
- ¿Qué limitaciones o riesgos tiene la calidad de los datos?

## 3. Estructura del repositorio

```text
aqualimpia_ciencia_datos/
├── data/
│   ├── raw/
│   │   └── dataset_set_A_aguas_residuales.xlsx
│   └── processed/
│       └── dataset_procesado.csv
├── docs/
│   └── informe_base.md
├── notebooks/
│   └── analisis_aqualimpia.ipynb
├── outputs/
│   ├── areas/
│   │   ├── area_operaciones.csv
│   │   ├── area_operaciones.xlsx
│   │   ├── area_gestion_ambiental.csv
│   │   └── area_gestion_ambiental.xlsx
│   ├── dashboard/
│   │   └── dashboard_exploratorio.html
│   ├── calidad_datos.csv
│   ├── correlaciones.csv
│   ├── outliers_zscore.csv
│   └── resumen_por_planta.csv
├── src/
│   ├── data_utils.py
│   ├── quality_utils.py
│   └── viz_utils.py
├── dashboard_streamlit.py
├── main.py
├── requirements.txt
└── README.md
```

## 4. Flujo de trabajo reproducible

1. Crear entorno virtual.
2. Instalar dependencias.
3. Ejecutar `main.py`.
4. Revisar archivos generados en `outputs/`.
5. Abrir el dashboard HTML o ejecutar el dashboard en Streamlit.
6. Subir el proyecto completo a GitHub.

## 5. Instalación

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 6. Ejecución del análisis

```bash
python main.py
```

## 7. Dashboard

Dashboard HTML autocontenido:

```bash
xdg-open outputs/dashboard/dashboard_exploratorio.html
```

Dashboard interactivo opcional:

```bash
streamlit run dashboard_streamlit.py
```

## 8. Resultados esperados

El proyecto genera:

- Dataset procesado con métricas derivadas.
- Resumen por planta.
- Evaluación de calidad de datos.
- Detección de outliers mediante z-score.
- Correlaciones estadísticas con SciPy.
- Archivos específicos para Operaciones.
- Archivos específicos para Gestión Ambiental.
- Dashboard exploratorio en HTML.

## 9. Calidad de datos

El análisis revisa:

- Valores nulos.
- Tipos de datos.
- Duplicados.
- Valores únicos por columna.
- Outliers estadísticos.
- Posibles limitaciones de interpretación.

## 10. Subida a GitHub

```bash
git init
git add .
git commit -m "Proyecto inicial de análisis AquaLimpia"
git branch -M main
git remote add origin https://github.com/USUARIO/aqualimpia-ciencia-datos.git
git push -u origin main
```
