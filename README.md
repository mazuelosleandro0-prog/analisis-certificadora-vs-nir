# 📊 Análisis Comparativo: Certificadora vs. NIR

Aplicación web interactiva (Streamlit) que compara los resultados de un laboratorio certificador con las lecturas de un equipo **NIR** (espectroscopía de infrarrojo cercano) para evaluar el desempeño predictivo del equipo, parámetro por parámetro. Incluye métricas de error, un **simulador de corrección del bias**, validación por regresión lineal y un **reporte PDF** descargable.

> **Autor:** Leandro Richard Mazuelos Pastrana
> **GitHub:** [mazuelosleandro0-prog](https://github.com/mazuelosleandro0-prog) · **LinkedIn:** [leandro-mazuelos](https://www.linkedin.com/in/leandro-mazuelos-3419612b1/)

---

## 📌 Contenido

1. [Cómo funciona](#-cómo-funciona)
2. [Métricas de desempeño](#-métricas-de-desempeño)
3. [Simulador de corrección del bias](#️-simulador-de-corrección-del-bias)
4. [Validación por regresión lineal](#-validación-por-regresión-lineal)
5. [Reporte PDF](#-reporte-pdf)
6. [Capturas](#️-capturas)
7. [Ejemplo de resultados](#-ejemplo-de-resultados)
8. [Tecnologías, estructura e instalación](#️-tecnologías)

---

## 🔄 Cómo funciona

1. **Carga:** se suben dos archivos `.xlsx`, uno de la certificadora y otro del equipo NIR.
2. **Cruce:** las muestras se emparejan por el código **RUMA**. Solo se analizan las muestras presentes en ambos archivos.
3. **Resumen general:** un gráfico de barras muestra el **error porcentual medio de cada parámetro**, ordenado de mayor a menor, para identificar de inmediato qué variables mide mejor y peor el NIR.
4. **Análisis por parámetro:** desde la barra lateral se elige el parámetro (Humedad, Grasa, Cenizas, Proteína, AGL, Cloruros o TBVN) y la app muestra:
   - Tarjetas con **Bias, MAE, MAPE y RMSE**.
   - **Tabla comparativa** por muestra (valor CERT, valor NIR y diferencia).
   - **Estadísticos descriptivos** de cada método.
   - **Histograma** de la distribución de errores.
   - **Gráfico CERT vs. NIR** por muestra, con orden configurable y simulador de bias.
   - **Regresión lineal** de validación.
   - Botón para **descargar el reporte PDF**.

---

## 📐 Métricas de desempeño

En todas las métricas la **diferencia** se define como `CERT − NIR`, tomando la certificadora como valor de referencia.

| Métrica | Qué mide | Cómo leerla |
|---|---|---|
| **Bias** | Promedio de las diferencias (`CERT − NIR`). Es el error sistemático del equipo. | Cercano a 0 = sin sesgo. **Negativo** = el NIR tiende a sobreestimar; **positivo** = tiende a subestimar. |
| **Error Absoluto Medio (MAE)** | Promedio de `|CERT − NIR|`. Tamaño típico del error, en las unidades del parámetro. | Cuanto menor, mejor. No distingue si el error es por exceso o por defecto. |
| **Error Porcentual Medio (MAPE)** | Error relativo promedio respecto al valor de la certificadora, en %. | Permite **comparar parámetros** con escalas distintas (es el valor del gráfico resumen). |
| **RMSE** | Raíz del error cuadrático medio. | Similar al MAE pero **penaliza más los errores grandes**; si es mucho mayor que el MAE, hay muestras atípicas. |

### Estadísticos descriptivos

Para cada método (CERT y NIR) se calculan: **cantidad** de muestras, **promedio**, **desviación estándar (DS)**, **mínimo**, **máximo** y **coeficiente de variación (CV %)** = `DS / |promedio| × 100`. Sirven para comprobar que ambos métodos ven una distribución similar de los datos.

### Distribución de errores

El histograma agrupa las diferencias `CERT − NIR` en 6 intervalos. Una distribución **centrada en 0** y estrecha indica buen desempeño; si está **desplazada** hacia un lado, hay sesgo; si tiene barras aisladas lejos del centro, hay **muestras atípicas**.

---

## 🎛️ Simulador de corrección del bias

Permite responder: *"¿cómo se vería la comparación si corrigiera el sesgo del equipo?"*

- **Control deslizante "Ajustar Corrección del Bias":** suma un valor constante a todas las lecturas **NIR** (paso de 0.01; parte en 0.00, es decir, sin corrección).
- Para **anular el sesgo** basta desplazar el slider al valor del Bias del parámetro. Por ejemplo, con un Bias de -0.1397, un ajuste de ≈ -0.14 centra las lecturas NIR sobre las de la certificadora.
- El **gráfico "Comparación CERT vs. NIR"** se actualiza en tiempo real con la curva NIR corregida, y muestra ambas series con sus marcadores por muestra.
- **Selector de orden:** las muestras pueden verse en *orden original*, *ascendente* o *descendente* según su diferencia, para identificar rápidamente las que más se alejan.
- Es una **simulación visual**: las tarjetas de métricas, la regresión y el reporte PDF siempre se calculan con los datos **originales**, sin corrección.

---

## 📉 Validación por regresión lineal

El gráfico **"Validación: CERT vs NIR"** enfrenta cada muestra (NIR en el eje X, certificadora en el eje Y) y ajusta una recta por mínimos cuadrados:

```
CERT = intercepto + pendiente · NIR
```

| Elemento | Interpretación |
|---|---|
| **Línea punteada (y = x)** | Concordancia perfecta: si los puntos caen sobre ella, ambos métodos dan el mismo resultado. |
| **Recta de regresión** | Relación real entre ambos métodos. |
| **Pendiente** | Cercana a 1 = sin error proporcional. Menor a 1 = el NIR sobreestima más a valores altos. |
| **Intercepto** | Cercano a 0 = sin desfase constante. |
| **R²** | Qué tan lineal y ajustada es la relación (1 = perfecta). |

---

## 📄 Reporte PDF

El botón **"Descargar reporte PDF"** genera un documento del parámetro seleccionado con:

1. **Resumen general:** fecha de descarga, parámetro evaluado, Bias, Error Porcentual Medio y Error Absoluto Medio.
2. **Gráfico** de comparación CERT vs. NIR por muestra.
3. **Estadísticos descriptivos** de ambos métodos.
4. **Datos evaluados:** tabla completa por RUMA con valor CERT, valor NIR y diferencia.

---

## 🖼️ Capturas

### 1. Carga de archivos
![Carga de archivos](docs/images/01_carga_archivos.png)

### 2. Error porcentual por variable
![Error por variable](docs/images/02_error_por_variable.png)

### 3. Análisis por parámetro (ejemplo: Humedad)
![Análisis de humedad](docs/images/03_analisis_humedad.png)

### 4. Filtro de parámetros
<img src="docs/images/04_filtro_parametros.png" alt="Filtro de parámetros" width="220">

### 5. Comparación CERT vs. NIR y simulador de bias
![Comparación por muestra](docs/images/05_comparacion_lineas.png)

### 6. Validación: regresión lineal
![Validación](docs/images/06_validacion_regresion.png)

### 7. Reporte PDF
| Resumen general | Estadísticos descriptivos | Datos evaluados |
|:---:|:---:|:---:|
| ![PDF 1](docs/images/07_reporte_pdf_resumen.png) | ![PDF 2](docs/images/08_reporte_pdf_estadisticos.png) | ![PDF 3](docs/images/09_reporte_pdf_datos.png) |

---

## 📈 Ejemplo de resultados

### Humedad (30 muestras)

| Métrica | Valor |
|---|---|
| Bias | -0.1397 |
| MAE | 0.1997 |
| MAPE | 2.74 % |
| RMSE | 0.25 |
| Regresión | CERT = 0.2800 + 0.9428 · NIR |
| R² | 0.9818 |

El NIR lee en promedio algo más alto que la certificadora (7.33 vs. 7.19) y la relación entre ambos métodos es casi lineal. Al ser la pendiente menor a 1, la diferencia aumenta ligeramente en las muestras con mayor humedad.

### Error porcentual por parámetro

| Parámetro | MAPE |
|---|---|
| Proteína | 1.55 % |
| Cenizas | 2.13 % |
| Humedad | 2.74 % |
| Grasa | 4.89 % |
| Cloruros | 8.07 % |
| AGL | 8.73 % |
| TBVN | 9.87 % |

El equipo concuerda mejor en los parámetros de composición (proteína, cenizas, humedad) y presenta mayor error en cloruros, AGL y TBVN.

---

## 🛠️ Tecnologías

| Uso | Librerías |
|---|---|
| Interfaz web | Streamlit |
| Datos y métricas | pandas, NumPy, scikit-learn |
| Gráficos interactivos | Plotly |
| Gráfico del reporte | Matplotlib, Seaborn |
| Reporte PDF | fpdf2 |
| Lectura de Excel | openpyxl |

## 📁 Estructura del proyecto

```
analisis-certificadora-vs-nir/
├── app.py              # Interfaz Streamlit (archivo principal)
├── Extraer.py          # Lectura de Excel, métricas, ajuste de bias, regresión y reporte PDF
├── Graficos.py         # Gráficos Plotly (error por variable, histograma, CERT vs NIR)
├── pyproject.toml      # Dependencias del proyecto (gestionado con uv)
├── uv.lock             # Versiones exactas de las dependencias
├── .python-version     # Versión de Python
├── .gitignore
├── README.md
└── docs/
    └── images/         # capturas de la aplicación
```

## 🚀 Instalación y uso

El proyecto se gestiona con [uv](https://docs.astral.sh/uv/). Si aún no lo tienes, instálalo siguiendo su documentación.

```bash
git clone https://github.com/mazuelosleandro0-prog/analisis-certificadora-vs-nir.git
cd analisis-certificadora-vs-nir
uv sync                          # crea el entorno e instala las dependencias
uv run streamlit run app.py      # inicia la aplicación
```

Sin uv, también funciona con `pip`: crea un entorno virtual e instala `streamlit pandas numpy scikit-learn plotly matplotlib seaborn fpdf2 openpyxl`.

## 📄 Formato de los archivos de entrada

Dos archivos `.xlsx` (certificadora y NIR) con una fila por muestra y estas columnas (no distingue mayúsculas ni espacios en los encabezados):

`RUMA` · `HUMEDAD` · `GRASA` · `CENIZAS` · `PROTEINA` · `AGL` · `CLORUROS` · `TBVN` · `HISTAMINA`*

\* `HISTAMINA` se lee pero se excluye del análisis. Las muestras se emparejan por `RUMA`; ambos archivos deben tener las mismas columnas de parámetros y el mismo formato de `RUMA`.

---

## 📬 Contacto

📧 mazuelosleandro0@gmail.com
