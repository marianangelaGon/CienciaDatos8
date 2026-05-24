# Informe base - AquaLimpia S. A.

## Portada

**Asignatura:** Ciencia de Datos  
**Semana:** 8  
**Caso:** AquaLimpia S. A.  
**Estudiante:** [Nombre del estudiante]  
**Fecha:** [Fecha de entrega]

## Introducción

AquaLimpia S. A. requiere analizar el desempeño de sus plantas de tratamiento de aguas residuales, debido a incumplimientos intermitentes en parámetros críticos como la DBO de salida y la eficiencia del tratamiento. Para abordar esta situación, se desarrolló un proyecto de ciencia de datos basado en Python, orientado a generar evidencia reproducible, visualizaciones exploratorias y archivos de salida para distintas áreas de la organización.

## Desarrollo

### 1. Abordaje analítico de la problemática

La problemática puede abordarse mediante un análisis exploratorio de datos que permita evaluar el comportamiento de cada planta, identificar incumplimientos normativos, revisar la eficiencia de remoción de DBO y estudiar posibles relaciones entre variables operacionales. La solución propuesta utiliza un flujo reproducible en Python con carga de datos, limpieza, generación de métricas, evaluación de calidad, visualización y exportación de resultados.

Las métricas principales utilizadas son:

- DBO de entrada y salida.
- Eficiencia porcentual de remoción de DBO.
- Caudal de entrada.
- Energía de aireación.
- Energía por metro cúbico tratado.
- Lodos generados.
- Estado de cumplimiento normativo.

### 2. Flujo de trabajo reproducible

El flujo de trabajo se organiza en etapas:

1. Carga del dataset oficial desde `data/raw/`.
2. Validación de columnas requeridas y tipos de datos.
3. Preparación de métricas derivadas.
4. Evaluación de calidad de datos.
5. Generación de resúmenes y archivos por área.
6. Construcción de dashboard exploratorio.
7. Documentación y versionamiento en Git.

Esta organización facilita que otra persona pueda ejecutar el proyecto y obtener los mismos resultados.

### 3. Documentación técnica

La documentación permite comprender los objetivos del proyecto, las decisiones tomadas, la estructura de carpetas, los comandos de ejecución y los resultados generados. Además, mejora la trazabilidad del análisis y facilita la revisión académica o técnica.

### 4. Código modular y reutilización

El proyecto separa funciones en archivos externos:

- `src/data_utils.py`: carga, preparación de métricas y salidas por área.
- `src/quality_utils.py`: calidad de datos, outliers y correlaciones.
- `src/viz_utils.py`: generación del dashboard exploratorio.

Esta modularidad evita repetir código, facilita pruebas, permite reutilizar funciones y mejora el mantenimiento del proyecto.

### 5. Riesgos por calidad deficiente de datos

Una calidad deficiente de datos puede generar conclusiones erróneas, alertas falsas o decisiones operacionales mal priorizadas. Entre los riesgos se encuentran:

- Fechas mal registradas que alteren tendencias temporales.
- Valores nulos en DBO, caudal o energía que impidan calcular indicadores.
- Duplicados que sobreestimen eventos de incumplimiento.
- Outliers no explicados que distorsionen promedios.
- Errores de clasificación en cumplimiento normativo.

Por ello, se evalúan nulos, duplicados, tipos de datos, valores únicos y outliers estadísticos.

### 6. Repositorio GitHub

El proyecto debe subirse a GitHub incluyendo:

- Notebook del análisis.
- Dataset utilizado.
- Scripts `.py`.
- Dashboard generado.
- Archivos de salida.
- Documentación técnica.
- Informe final.

**Enlace del repositorio:** [Agregar enlace aquí]

## Conclusiones

El proyecto permite transformar datos operacionales y ambientales en información útil para AquaLimpia S. A. A través del análisis reproducible, la empresa puede identificar plantas con menor desempeño, revisar alertas operacionales y respaldar reportes ambientales. La modularidad del código y la documentación técnica fortalecen la transparencia del proceso y permiten que el análisis sea replicado o ampliado en futuras evaluaciones.

## Referencias

- McKinney, W. (2022). *Python for Data Analysis*. O'Reilly Media.
- Pandas Development Team. (2024). *pandas documentation*. https://pandas.pydata.org/docs/
- SciPy Community. (2024). *SciPy documentation*. https://docs.scipy.org/doc/scipy/
- Plotly Technologies Inc. (2024). *Plotly Python documentation*. https://plotly.com/python/
- Streamlit. (2024). *Streamlit documentation*. https://docs.streamlit.io/
